"""Fetch and parse the public daily market-price report from MSAMB."""

from copy import deepcopy
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import threading
import tempfile
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from psycopg2.extras import execute_values
import requests


SOURCE_URL = "https://www.msamb.com/Sakal.aspx"
AGMARKNET_API_URL = "https://api.agmarknet.gov.in/v1/dashboard-data/"
MAX_RESPONSE_BYTES = 5 * 1024 * 1024
CACHE_TTL_SECONDS = max(60, int(os.environ.get("MARKET_PRICE_CACHE_SECONDS", "900")))
CACHE_FILE = Path(__file__).resolve().parent / "data" / "market_prices_cache.json"


class MarketPriceError(RuntimeError):
    """Raised when the official market report cannot be loaded or parsed."""


class _TableRowParser(HTMLParser):
    """Collect text from table rows without relying on a third-party parser."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows = []
        self._row = None
        self._cell = None

    def handle_starttag(self, tag, _attrs):
        tag = tag.lower()
        if tag == "tr":
            self._row = []
        elif tag in {"td", "th"} and self._row is not None:
            self._cell = []

    def handle_data(self, data):
        if self._cell is not None:
            self._cell.append(data)

    def handle_endtag(self, tag):
        tag = tag.lower()
        if tag in {"td", "th"} and self._cell is not None:
            value = " ".join("".join(self._cell).split())
            self._row.append(value)
            self._cell = None
        elif tag == "tr" and self._row is not None:
            if self._row:
                self.rows.append(self._row)
            self._row = None
            self._cell = None


def _number(value):
    cleaned = value.replace(",", "").strip()
    try:
        return int(cleaned)
    except ValueError:
        try:
            return float(cleaned)
        except ValueError:
            return None


def _report_date(value):
    try:
        return datetime.strptime(value.strip(), "%d/%m/%Y").date()
    except ValueError:
        return None


def parse_market_price_html(html):
    """Return normalized records from an MSAMB Sakal.aspx HTML response."""
    parser = _TableRowParser()
    parser.feed(html)

    records = []
    for cells in parser.rows:
        if len(cells) != 9:
            continue

        report_date = _report_date(cells[0])
        if report_date is None:
            continue

        records.append({
            "date": report_date.isoformat(),
            "displayDate": report_date.strftime("%d/%m/%Y"),
            "crop": cells[1],
            "market": cells[2],
            "variety": cells[3],
            "unit": cells[4],
            "arrivals": _number(cells[5]),
            "minimumPrice": _number(cells[6]),
            "maximumPrice": _number(cells[7]),
            "averagePrice": _number(cells[8]),
        })

    if not records:
        raise MarketPriceError("The MSAMB report did not contain any market-price rows.")
    return records


def _download_report():
    request = Request(
        SOURCE_URL,
        headers={
            "User-Agent": "AgriHelper/1.0 (+daily crop market prices)",
            "Accept": "text/html,application/xhtml+xml",
            "Accept-Language": "mr,en;q=0.8",
        },
    )

    try:
        with urlopen(request, timeout=15) as response:
            raw = response.read(MAX_RESPONSE_BYTES + 1)
            if len(raw) > MAX_RESPONSE_BYTES:
                raise MarketPriceError("The MSAMB report was unexpectedly large.")
            charset = response.headers.get_content_charset() or "utf-8"
    except (HTTPError, URLError, TimeoutError, OSError) as error:
        raise MarketPriceError("The MSAMB market report is temporarily unavailable.") from error

    try:
        return raw.decode(charset, errors="replace")
    except LookupError:
        return raw.decode("utf-8", errors="replace")


_cache_lock = threading.Lock()
_refresh_download_lock = threading.Lock()
_cache = {
    "storedAt": 0.0,
    "payload": None,
    "refreshing": False,
    "diskChecked": False,
}

_history_sync_lock = threading.Lock()
_last_history_fetch = None


def _build_payload(records):
    report_dates = sorted({item["date"] for item in records}, reverse=True)
    return {
        "source": {
            "name": "Maharashtra State Agricultural Marketing Board (MSAMB)",
            "url": SOURCE_URL,
        },
        "fetchedAt": datetime.now(timezone.utc).isoformat(),
        "latestDate": report_dates[0],
        "reportDates": report_dates,
        "count": len(records),
        "prices": records,
        "stale": False,
    }


def _payload_timestamp(payload):
    try:
        return datetime.fromisoformat(payload["fetchedAt"]).timestamp()
    except (KeyError, TypeError, ValueError):
        return 0.0


def _valid_payload(payload):
    return (
        isinstance(payload, dict)
        and isinstance(payload.get("prices"), list)
        and bool(payload["prices"])
        and isinstance(payload.get("reportDates"), list)
        and bool(payload["reportDates"])
        and bool(payload.get("latestDate"))
    )


def _load_disk_cache():
    try:
        payload = json.loads(CACHE_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError, TypeError):
        return None
    return payload if _valid_payload(payload) else None


def _save_disk_cache(payload):
    """Persist the last good report so a server restart remains fast."""
    CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=CACHE_FILE.parent,
            prefix="market_prices_",
            suffix=".tmp",
            delete=False,
        ) as temporary:
            temporary_path = Path(temporary.name)
            json.dump(payload, temporary, ensure_ascii=False, separators=(",", ":"))
        os.replace(temporary_path, CACHE_FILE)
    except OSError:
        if temporary_path is not None:
            try:
                temporary_path.unlink(missing_ok=True)
            except OSError:
                pass


def refresh_market_prices():
    """Download the current MSAMB report and replace the runtime/disk cache."""
    # Only one request/process thread should download and rewrite the shared
    # cache at a time. This also prevents a manual refresh racing the worker.
    with _refresh_download_lock:
        payload = _build_payload(parse_market_price_html(_download_report()))
        with _cache_lock:
            _cache["storedAt"] = time.time()
            _cache["payload"] = payload
            _cache["refreshing"] = False
        _save_disk_cache(payload)
        return deepcopy(payload)


def _refresh_cache():
    try:
        refresh_market_prices()
    except MarketPriceError:
        with _cache_lock:
            _cache["refreshing"] = False


def _history_rows(payload):
    """Return de-duplicated SQL rows from a normalized market payload."""
    rows_by_key = {}
    for item in payload.get("prices", []):
        key = (
            item.get("date"),
            item.get("crop"),
            item.get("market"),
            item.get("variety"),
            item.get("unit"),
        )
        if not key[0] or not key[1]:
            continue
        rows_by_key[key] = (
            *key,
            item.get("arrivals"),
            item.get("minimumPrice"),
            item.get("maximumPrice"),
            item.get("averagePrice"),
        )
    return list(rows_by_key.values())


def sync_market_price_history(connection, payload, *, force=False):
    """Replace stored snapshots for the report dates in ``payload``.

    Replacing a complete date inside one transaction makes repeated hourly or
    daily runs idempotent even when the table was created without a unique key.
    """
    global _last_history_fetch

    fetched_at = payload.get("fetchedAt")
    rows = _history_rows(payload)
    if not rows:
        raise MarketPriceError("There are no valid market-price rows to store.")

    with _history_sync_lock:
        if not force and fetched_at and fetched_at == _last_history_fetch:
            return 0

        report_dates = sorted({row[0] for row in rows})
        cursor = connection.cursor()
        try:
            cursor.execute(
                "SELECT pg_advisory_xact_lock(%s)",
                (186504271,),
            )
            cursor.execute(
                "DELETE FROM market_price_history WHERE price_date = ANY(%s::date[])",
                (report_dates,),
            )
            execute_values(
                cursor,
                """
                INSERT INTO market_price_history (
                    price_date, crop, market_committee, variety_grade, unit,
                    arrivals, minimum_price, maximum_price, average_price
                ) VALUES %s
                """,
                rows,
                page_size=500,
            )
            connection.commit()
        except Exception:
            connection.rollback()
            raise
        finally:
            cursor.close()

        _last_history_fetch = fetched_at
        return len(rows)


def _json_number(value):
    """Convert PostgreSQL Decimal values into JSON-safe numbers."""
    if value is None:
        return None
    number = float(value)
    return int(number) if number.is_integer() else number


def load_market_price_history(connection, *, limit_dates=2):
    """Read recent complete report dates from PostgreSQL for the history UI."""
    limit_dates = max(1, min(int(limit_dates), 60))
    cursor = connection.cursor()
    try:
        cursor.execute(
            """
            WITH recent_dates AS (
                SELECT DISTINCT price_date
                FROM market_price_history
                ORDER BY price_date DESC
                LIMIT %s
            )
            SELECT h.price_date, h.crop, h.market_committee, h.variety_grade,
                   h.unit, h.arrivals, h.minimum_price, h.maximum_price,
                   h.average_price
            FROM market_price_history h
            INNER JOIN recent_dates d ON d.price_date = h.price_date
            ORDER BY h.price_date DESC, h.crop, h.market_committee,
                     h.variety_grade, h.unit
            """,
            (limit_dates,),
        )
        rows = cursor.fetchall()
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()

    return [
        {
            "date": row[0].isoformat(),
            "crop": row[1],
            "market": row[2] or "",
            "variety": row[3] or "",
            "unit": row[4] or "",
            "arrivals": _json_number(row[5]),
            "minimumPrice": _json_number(row[6]),
            "maximumPrice": _json_number(row[7]),
            "averagePrice": _json_number(row[8]),
        }
        for row in rows
    ]


def list_market_price_history_dates(connection, *, limit_dates=60):
    """Return saved report dates without loading every historical row."""
    limit_dates = max(1, min(int(limit_dates), 366))
    cursor = connection.cursor()
    try:
        cursor.execute(
            """
            SELECT DISTINCT price_date
            FROM market_price_history
            ORDER BY price_date DESC
            LIMIT %s
            """,
            (limit_dates,),
        )
        values = [row[0].isoformat() for row in cursor.fetchall()]
        connection.commit()
        return values
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()


def load_market_price_history_date(connection, report_date):
    """Read one saved report date for lazy loading in the browser."""
    if isinstance(report_date, str):
        report_date = date.fromisoformat(report_date)
    cursor = connection.cursor()
    try:
        cursor.execute(
            """
            SELECT price_date, crop, market_committee, variety_grade, unit,
                   arrivals, minimum_price, maximum_price, average_price
            FROM market_price_history
            WHERE price_date = %s
            ORDER BY crop, market_committee, variety_grade, unit
            """,
            (report_date,),
        )
        rows = cursor.fetchall()
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()

    return [
        {
            "date": row[0].isoformat(),
            "crop": row[1],
            "market": row[2] or "",
            "variety": row[3] or "",
            "unit": row[4] or "",
            "arrivals": _json_number(row[5]),
            "minimumPrice": _json_number(row[6]),
            "maximumPrice": _json_number(row[7]),
            "averagePrice": _json_number(row[8]),
        }
        for row in rows
    ]


def load_market_price_month_crops(connection, *, days=30):
    """Return raw crop names available in a recent window or all saved dates."""
    cursor = connection.cursor()
    try:
        cursor.execute("SELECT MIN(price_date), MAX(price_date) FROM market_price_history")
        earliest_date, end_date = cursor.fetchone()
        if end_date is None:
            connection.commit()
            return {'startDate': None, 'endDate': None, 'crops': []}

        start_date = earliest_date if days is None else end_date - timedelta(
            days=max(1, min(int(days), 366)) - 1
        )
        cursor.execute(
            """
            SELECT DISTINCT crop
            FROM market_price_history
            WHERE price_date BETWEEN %s AND %s
              AND crop IS NOT NULL AND crop <> ''
            ORDER BY crop
            """,
            (start_date, end_date),
        )
        crops = [row[0] for row in cursor.fetchall()]
        connection.commit()
        return {
            'startDate': start_date.isoformat(),
            'endDate': end_date.isoformat(),
            'crops': crops,
        }
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()


def load_market_price_month_records(connection, crop_names, *, days=30):
    """Load one crop's prices from a recent window or all saved dates."""
    crop_names = sorted({str(value).strip() for value in crop_names if str(value).strip()})
    if not crop_names:
        return {'startDate': None, 'endDate': None, 'prices': []}

    cursor = connection.cursor()
    try:
        cursor.execute("SELECT MIN(price_date), MAX(price_date) FROM market_price_history")
        earliest_date, end_date = cursor.fetchone()
        if end_date is None:
            connection.commit()
            return {'startDate': None, 'endDate': None, 'prices': []}

        start_date = earliest_date if days is None else end_date - timedelta(
            days=max(1, min(int(days), 366)) - 1
        )
        cursor.execute(
            """
            SELECT price_date, crop, market_committee, variety_grade, unit,
                   arrivals, minimum_price, maximum_price, average_price
            FROM market_price_history
            WHERE price_date BETWEEN %s AND %s
              AND crop = ANY(%s)
              AND average_price IS NOT NULL
            ORDER BY price_date, market_committee, variety_grade, unit
            """,
            (start_date, end_date, crop_names),
        )
        rows = cursor.fetchall()
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()

    return {
        'startDate': start_date.isoformat(),
        'endDate': end_date.isoformat(),
        'prices': [
            {
                'date': row[0].isoformat(),
                'crop': row[1],
                'market': row[2] or '',
                'variety': row[3] or '',
                'unit': row[4] or '',
                'arrivals': _json_number(row[5]),
                'minimumPrice': _json_number(row[6]),
                'maximumPrice': _json_number(row[7]),
                'averagePrice': _json_number(row[8]),
            }
            for row in rows
        ],
    }


def _agmarknet_number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def normalize_agmarknet_records(records, report_date):
    """Normalize official Agmarknet market-detail rows for our SQL table."""
    report_date = report_date.isoformat() if hasattr(report_date, "isoformat") else str(report_date)
    normalized = []
    for item in records:
        if item.get("status") != "Reported Markets":
            continue
        modal_price = _agmarknet_number(item.get("modal_price_wt"))
        if modal_price is None:
            continue

        arrivals = _agmarknet_number(item.get("arrival_qty"))
        arrival_unit = str(item.get("unit_name_arrival") or "").lower()
        # MSAMB expresses ordinary arrivals in quintals. Convert the official
        # Agmarknet metric-tonne value so historical and live rows are alike.
        if arrivals is not None and "tonne" in arrival_unit:
            arrivals *= 10

        price_unit = str(item.get("unit_name_price") or "").strip()
        unit = "Quintal" if "quintal" in price_unit.lower() else price_unit.replace("Rs./", "")
        normalized.append({
            "date": report_date,
            "crop": str(item.get("cmdt_name") or "").strip(),
            "market": str(item.get("mkt_name") or "").strip(),
            "variety": "Not specified",
            "unit": unit or "Quintal",
            "arrivals": arrivals,
            "minimumPrice": None,
            "maximumPrice": None,
            "averagePrice": modal_price,
        })
    return normalized


def fetch_agmarknet_market_history_day(report_date, *, request_delay=1.6):
    """Fetch every reported Maharashtra market/commodity row for one day.

    This uses Agmarknet 2.0's public market-details dashboard. The report
    exposes official arrivals and modal price, but not minimum/maximum price.
    """
    if isinstance(report_date, str):
        report_date = date.fromisoformat(report_date)
    headers = {
        "User-Agent": "Mozilla/5.0 AgriHelper/1.0",
        "Accept": "application/json",
        "Content-Type": "application/json",
        "Origin": "https://agmarknet.gov.in",
        "Referer": "https://agmarknet.gov.in/",
    }
    base_body = {
        "dashboard": "market_details_sp",
        "date": report_date.isoformat(),
        "group": [100000],
        "commodity": [100001],
        "state": [20],
        "district": [100007],
        "market": [100009],
        "status": "100012",
        "limit": 500,
        "format": "json",
    }
    raw_records = []
    page = 1
    total_pages = 1
    while page <= total_pages:
        body = {**base_body, "page": page}
        response = None
        for attempt in range(4):
            try:
                response = requests.post(
                    AGMARKNET_API_URL,
                    headers=headers,
                    json=body,
                    timeout=90,
                )
            except requests.RequestException as error:
                if attempt == 3:
                    raise MarketPriceError(
                        f"Agmarknet history is unavailable for {report_date}."
                    ) from error
                time.sleep(2 ** attempt)
                continue

            if response.status_code == 200:
                break
            if response.status_code == 429 or response.status_code >= 500:
                if attempt == 3:
                    break
                time.sleep(max(request_delay, 2 ** attempt))
                continue
            raise MarketPriceError(
                f"Agmarknet rejected history date {report_date} "
                f"with HTTP {response.status_code}."
            )

        if response is None or response.status_code != 200:
            raise MarketPriceError(f"Agmarknet history is unavailable for {report_date}.")
        try:
            payload = response.json()
        except ValueError as error:
            raise MarketPriceError("Agmarknet returned invalid history data.") from error
        if payload.get("status") != "success":
            raise MarketPriceError(payload.get("message") or "Agmarknet history could not be loaded.")

        raw_records.extend(payload.get("data", {}).get("records", []))
        total_pages = int(payload.get("pagination", {}).get("total_pages") or 1)
        page += 1
        if page <= total_pages:
            time.sleep(max(0, float(request_delay)))

    records = normalize_agmarknet_records(raw_records, report_date)
    return {
        "source": {
            "name": "AGMARKNET, Directorate of Marketing and Inspection",
            "url": "https://agmarknet.gov.in/",
        },
        "fetchedAt": datetime.now(timezone.utc).isoformat(),
        "latestDate": report_date.isoformat(),
        "reportDates": [report_date.isoformat()] if records else [],
        "count": len(records),
        "prices": records,
        "stale": False,
    }


def sync_market_price_history_if_date_missing(connection, payload):
    """Store a backfill date only when no rows for that date exist already."""
    report_dates = payload.get("reportDates") or []
    if len(report_dates) != 1:
        raise MarketPriceError("A history backfill payload must contain exactly one date.")
    cursor = connection.cursor()
    try:
        cursor.execute(
            "SELECT EXISTS (SELECT 1 FROM market_price_history WHERE price_date = %s)",
            (report_dates[0],),
        )
        already_saved = bool(cursor.fetchone()[0])
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
    if already_saved:
        return 0
    return sync_market_price_history(connection, payload, force=True)


def merge_market_price_history(payload, history_records):
    """Combine a live snapshot with SQL history without duplicate entries."""
    merged = deepcopy(payload)
    records_by_key = {}

    # SQL is loaded first so the freshly downloaded record wins for a key.
    for item in [*history_records, *merged.get("prices", [])]:
        key = (
            item.get("date"), item.get("crop"), item.get("market"),
            item.get("variety"), item.get("unit"),
        )
        if key[0] and key[1]:
            records_by_key[key] = item

    records = list(records_by_key.values())
    records.sort(key=lambda item: (
        str(item.get("crop") or ""), str(item.get("market") or ""),
        str(item.get("variety") or ""), str(item.get("unit") or ""),
    ))
    records.sort(key=lambda item: item.get("date") or "", reverse=True)
    report_dates = sorted({item["date"] for item in records}, reverse=True)

    merged["prices"] = records
    merged["reportDates"] = report_dates
    merged["count"] = len(records)
    merged["historyDateCount"] = len(report_dates)
    if report_dates and not merged.get("latestDate"):
        merged["latestDate"] = report_dates[0]
    return merged


def get_market_prices(*, refresh_stale_in_background=True):
    """Return the last good cache, optionally refreshing stale data in back."""
    now = time.time()
    needs_initial_download = False
    with _cache_lock:
        if not _cache["diskChecked"]:
            disk_payload = _load_disk_cache()
            _cache["diskChecked"] = True
            if disk_payload:
                _cache["payload"] = disk_payload
                _cache["storedAt"] = _payload_timestamp(disk_payload)

        if _cache["payload"]:
            is_stale = now - _cache["storedAt"] >= CACHE_TTL_SECONDS
            if (
                is_stale
                and refresh_stale_in_background
                and not _cache["refreshing"]
            ):
                _cache["refreshing"] = True
                threading.Thread(
                    target=_refresh_cache,
                    name="msamb-market-price-refresh",
                    daemon=True,
                ).start()

            cached_payload = deepcopy(_cache["payload"])
            cached_payload["stale"] = is_stale
            return cached_payload

        needs_initial_download = True

    # There is no previous report yet, so the first request must wait for
    # MSAMB. Keep the network request outside _cache_lock.
    if needs_initial_download:
        return refresh_market_prices()

    raise MarketPriceError("The MSAMB market report is temporarily unavailable.")
