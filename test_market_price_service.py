import unittest

from market_price_service import (
    _history_rows,
    merge_market_price_history,
    normalize_agmarknet_records,
    parse_market_price_html,
)
from market_price_translation import (
    canonical_market_committee,
    canonical_market_crop,
    localize_market_crop_name,
    market_crop_aliases,
)


class MarketPriceServiceTests(unittest.TestCase):
    def test_msamb_rows_are_normalized_for_the_api(self):
        html = """
        <table>
          <tr><th>Date</th><th>Crop</th><th>Market</th><th>Variety</th>
              <th>Unit</th><th>Arrivals</th><th>Min</th><th>Max</th><th>Avg</th></tr>
          <tr><td>25/11/2026</td><td>Tomato</td><td>Pune</td><td>Local</td>
              <td>Quintal</td><td>1,250</td><td>700</td><td>1600</td><td>1000</td></tr>
        </table>
        """
        records = parse_market_price_html(html)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]['date'], '2026-11-25')
        self.assertEqual(records[0]['arrivals'], 1250)
        self.assertEqual(records[0]['averagePrice'], 1000)

    def test_sql_rows_are_deduplicated_by_market_identity(self):
        item = {
            'date': '2026-11-25', 'crop': 'Tomato', 'market': 'Pune',
            'variety': 'Local', 'unit': 'Quintal', 'arrivals': 10,
            'minimumPrice': 700, 'maximumPrice': 1600, 'averagePrice': 1000,
        }
        updated = {**item, 'arrivals': 12, 'averagePrice': 1100}
        rows = _history_rows({'prices': [item, updated]})
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][5], 12)
        self.assertEqual(rows[0][8], 1100)

    def test_live_prices_override_same_sql_history_record(self):
        history = [{
            'date': '2026-12-05', 'crop': 'Tomato', 'market': 'Pune',
            'variety': 'Local', 'unit': 'Quintal', 'arrivals': 10,
            'minimumPrice': 700, 'maximumPrice': 1600, 'averagePrice': 1000,
        }, {
            'date': '2026-12-04', 'crop': 'Onion', 'market': 'Pune',
            'variety': 'Local', 'unit': 'Quintal', 'arrivals': 20,
            'minimumPrice': 800, 'maximumPrice': 1800, 'averagePrice': 1200,
        }]
        live = {
            'latestDate': '2026-12-05', 'reportDates': ['2026-12-05'],
            'prices': [{**history[0], 'averagePrice': 1100}],
        }

        merged = merge_market_price_history(live, history)

        self.assertEqual(merged['reportDates'], ['2026-12-05', '2026-12-04'])
        self.assertEqual(merged['historyDateCount'], 2)
        self.assertEqual(len(merged['prices']), 2)
        self.assertEqual(merged['prices'][0]['averagePrice'], 1100)

    def test_agmarknet_market_rows_are_normalized_for_history(self):
        records = normalize_agmarknet_records([{
            'status': 'Reported Markets',
            'mkt_name': 'APMC Pune ',
            'cmdt_name': 'Tomato',
            'arrival_qty': '2.50',
            'modal_price_wt': '1250.00',
            'unit_name_price': 'Rs./Quintal',
            'unit_name_arrival': 'Metric Tonnes',
        }], '2026-11-01')

        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]['date'], '2026-11-01')
        self.assertEqual(records[0]['arrivals'], 25)
        self.assertEqual(records[0]['unit'], 'Quintal')
        self.assertIsNone(records[0]['minimumPrice'])
        self.assertEqual(records[0]['averagePrice'], 1250)

    def test_month_chart_combines_english_and_marathi_crop_history(self):
        self.assertEqual(canonical_market_crop('टोमॅटो'), 'Tomato')
        self.assertIn('Tomato', market_crop_aliases('Tomato'))
        self.assertIn('टोमॅटो', market_crop_aliases('Tomato'))
        self.assertEqual(localize_market_crop_name('Tomato', 'hi'), 'टमाटर')
        self.assertEqual(localize_market_crop_name('Tomato', 'mr'), 'टोमॅटो')

    def test_month_chart_combines_apmc_and_committee_market_names(self):
        self.assertEqual(canonical_market_committee('APMC Pune'), 'Pune')
        self.assertEqual(canonical_market_committee('पुणे'), 'Pune')


if __name__ == '__main__':
    unittest.main()
