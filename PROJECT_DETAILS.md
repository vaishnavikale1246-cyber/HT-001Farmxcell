# AgriHelper - Complete Project Details

> **Project:** AgriHelper - Smart Crop & Farming Assistant
>
> **Hackathon:** HT-001Farmxcell
>
> **Repository:** https://github.com/vaishnavikale1246-cyber/HT-001Farmxcell
>
> **Last updated:** 17 December 2026
>
> **Current status:** Development prototype with working core features

## 1. Project overview

AgriHelper is a responsive, multilingual web platform that brings practical
farming information and decision-support tools into one application. It helps
farmers review crop and fertilizer guidance, check live weather, follow a crop
calendar, explore government loans, compare Maharashtra market prices, and
screen plant-leaf images for possible diseases.

The current application is no longer a frontend-only demonstration. It uses:

- A Flask backend for authentication, APIs, administration, and file handling
- PostgreSQL for users, catalogs, translations, calendar data, market history,
  and analytics
- A vanilla JavaScript single-page interface for the farmer dashboard
- A bundled TensorFlow/Keras model for plant-disease classification
- External services for weather, geocoding, and agricultural market data

AgriHelper should be treated as decision support rather than a replacement for
qualified agricultural, financial, or plant-health advice.

## 2. Problem statement

Farmers often need to make decisions using information that is scattered
across many sources. Common challenges include:

1. Choosing crops that fit the season, soil, water availability, and region
2. Understanding fertilizer nutrients, dosage, timing, and safe application
3. Responding to sudden rain, heat, humidity, wind, or frost conditions
4. Finding useful government loan and support-scheme information
5. Comparing crop prices across dates and market committees
6. Planning farm activities throughout a crop cycle
7. Identifying possible plant diseases early from visible leaf symptoms
8. Accessing the same information in a familiar language and on a mobile device

AgriHelper addresses these needs through a single farmer-focused dashboard.

## 3. Main features

### 3.1 Crop information

The crop module provides a searchable catalog with information such as crop
category, season, soil, water requirements, growth duration, expected yield,
common diseases, and recommended farming practices.

Crop records are stored in PostgreSQL, can be translated, and can be managed
from the administrator interface.

### 3.2 Fertilizer guidance

The fertilizer module explains fertilizer type, nutrient composition, suitable
crops, dosage, application timing and methods, benefits, usage instructions,
and safety precautions.

The interface includes product images and neutral fallbacks. Automated tests
verify that unrelated products do not incorrectly reuse representative images.
Fertilizer is not presented as a cure for fungal, bacterial, viral, or mite
diseases.

### 3.3 Live weather intelligence

The weather module currently uses Open-Meteo rather than OpenWeatherMap.

It provides:

- City search using Open-Meteo geocoding
- Current temperature, apparent temperature, humidity, precipitation, wind,
  and pressure
- Five-day forecast
- GPS-based location lookup
- Reverse-geocoded place labels through BigDataCloud
- Remembered recent location
- Rule-based agricultural alerts for rain, heat, cold, humidity, wind, and
  pest-favorable conditions

Weather requests are made directly from the browser, so network access is
required for live information.

### 3.4 Government loans

The loan module provides searchable and filterable information about financial
support options, including scheme type, region, interest information, maximum
amount where available, eligibility, benefits, and application guidance.

Loan records are stored in PostgreSQL and can be translated and administered.
Users should verify financial details with the official provider before acting.

### 3.5 Daily and historical market prices

The market-price module focuses on Maharashtra agricultural markets.

Current capabilities include:

- Live daily reports from the Maharashtra State Agricultural Marketing Board
  (MSAMB)
- Crop, market committee, and date filters
- Arrivals, minimum, maximum, and average/modal price information
- Localized crop, market, grade, and unit names
- Market autocomplete and remembered local-market filter
- Manual refresh action and incremental table rendering
- Monthly price chart by crop and market
- PDF export from the market-price page
- A persistent runtime/disk cache and PostgreSQL history snapshots
- Agmarknet backfill for missing historical dates

The default live cache duration is 15 minutes. A background worker synchronizes
market history hourly by default and uses a PostgreSQL advisory lock to prevent
duplicate workers from writing simultaneously.

When MSAMB is unavailable, the application can use the last good cached report
and identifies it as stale. Agmarknet backfill preserves existing MSAMB dates
and does not estimate unavailable minimum or maximum prices.

### 3.6 Smart crop calendar

The smart-calendar module provides preplanned crop activity schedules with:

- Crop and year selection
- Crops suitable for planting in the selected month
- Monthly crop activities
- Localized calendar labels and descriptions
- Calendar history and summary information
- Weather-aware context based on the user's location

Calendar profiles and activities are stored in PostgreSQL and initialized from
the included SQL schemas and seed files.

### 3.7 AI-assisted disease detection

Authenticated farmers can upload a leaf image for classification. The current
disease pipeline includes:

- JPG, JPEG, PNG, and WebP support with a 10 MB request limit
- A bundled TensorFlow/Keras model
- Background model loading and graph tracing when Flask starts
- A readiness API at `/api/disease-model-status`
- Localized symptoms, causes, prevention, and cautious nutrient guidance
- Disease-detection history and administrator analytics

The model was trained from the 38-class color-image collection in the
[PlantVillage dataset](https://github.com/spMohanty/PlantVillage-Dataset).

| Metric | Recorded value |
|---|---:|
| Input image size | 160 x 160 pixels |
| Number of classes | 38 |
| Head-training epochs | 1 |
| Fine-tuning epochs | 0 |
| Training accuracy | 84.23% |
| Validation accuracy | 87.49% |
| Validation top-3 accuracy | 98.09% |
| Runtime model size | About 10.2 MB |

These are training-run metrics, not independent field-validation results.
PlantVillage uses controlled backgrounds, so real-farm performance must be
evaluated separately. Serious or uncertain cases should be confirmed with a
qualified local agricultural expert.

## 4. Languages and localization

AgriHelper supports English (`en`), Hindi (`hi`), and Marathi (`mr`).

Static interface text is provided by `js/i18n.js`. Database-backed translations
are supported for crop, fertilizer, loan, and calendar content. Administrators
can manage translations from the translation dashboard.

Market crop, market committee, grade, and unit names are normalized before
localization so filters and charts can combine source records written in
different languages.

## 5. Users, authentication, and administration

### Farmer access

- Guests can view the feature catalog.
- Registration creates a normal `user` account only.
- Passwords are hashed with Werkzeug before database storage.
- A user's preferred language is saved with the account.
- Authenticated farmers can access protected features and APIs.

### Administrator access

Administrators can view analytics, manage crops, fertilizers, loans, and
translations, and manage administrator access through Flask CLI commands.

Public registration cannot grant administrator privileges. The application
limits administrator accounts to two through its management-command logic.

### Administrator dashboard

The administrator dashboard is available at `/dashboard` and is rendered from
`templates/admin/dashboard.html`. Only a session with `role='admin'` can open
the dashboard or use the analytics API. Non-admin requests to
`/admin/api/analytics` receive an HTTP 403 response.

The sidebar provides direct access to:

- Dashboard and farmer analytics
- Crop management
- Fertilizer management
- Government-loan management
- Translation management
- Administrator logout

#### Analytics overview

The analytics area reads actual PostgreSQL activity through
`/admin/api/analytics`. It displays eight summary metrics:

| Metric | Meaning |
|---|---|
| Total Farmers | Registered accounts whose role is `user` |
| Total Crops | Crop records in PostgreSQL |
| Total Fertilizers | Fertilizer records in PostgreSQL |
| Total Loans | Loan/scheme records in PostgreSQL |
| Crop Interests | Distinct farmer-and-crop interactions from crop or calendar views |
| Disease Uploads | Successful AI disease analyses |
| Fertilizer Interactions | Recorded fertilizer-information views |
| Total Activities | All farmer actions matching the current filters |

Administrators can filter analytics by:

- Date range: all tracked activity, last 7 days, last 30 days, or current year
- Crop
- Predicted disease
- Fertilizer
- Activity type

Tracked activity types currently include login, crop view, fertilizer view,
disease upload, weather view, loan view, crop search, fertilizer search, and
smart-calendar view. Filter changes reload the analytics from PostgreSQL, and
the reset action returns all fields to the unfiltered view.

#### Dashboard charts and insights

The dashboard renders:

- Crop-wise farmer interest
- Disease-detection activity grouped by crop
- Most frequently detected diseases
- Fertilizer information interest
- Monthly farmer activity over time
- Highest and lowest recorded disease-prediction labels
- Most-viewed fertilizer and fertilizer type

Disease charts represent AgriHelper upload and prediction activity. They do
not measure real-world disease prevalence and must not be interpreted as an
epidemiological report.

#### Dashboard tables

The dashboard also displays:

- **Top five crops:** crop views, disease uploads, and interested-farmer counts
- **Recent farmer activity:** the latest 15 recorded events, including farmer,
  activity label, related resource, and timestamp

Analytics only include activity recorded after tracking was enabled; earlier
usage cannot be reconstructed. API responses use `Cache-Control: no-store` so
an administrator sees current database results rather than a cached report.

#### Content-management tools

The dashboard's quick actions open three main management modules:

- **Manage Crops:** list, add, and remove crop records, including scientific
  name, category, season, duration, soil, pH, temperature, rainfall, yield,
  market price, and estimated profit.
- **Manage Fertilizers:** list, add, and remove fertilizer records, including
  type, nutrients, dosage, and description.
- **Manage Loans:** list, add, and remove loan or government-scheme records,
  including type, region, interest rate, maximum amount, eligibility, benefits,
  and application details.

The translation panel can create, update, publish, and delete reviewed Hindi
and Marathi translations for crops, fertilizers, loans, calendar profiles,
calendar activities, and calendar disease risks. Saving an existing
entity/field/language combination updates it instead of creating a duplicate.

#### Analytics initialization

The additive analytics tables must be initialized once:

```powershell
python -m flask --app app init-analytics
```

If analytics storage has not been initialized, the API returns a service error
with this setup instruction. Failures in analytics recording are designed not
to block the farmer's main action, such as login or disease prediction.

## 6. System architecture

```text
Farmer/Admin Browser
        |
        | HTML, CSS, JavaScript, forms, JSON APIs
        v
Flask Application (app.py)
        |
        +-- Authentication and sessions
        +-- Crop, fertilizer, loan, and translation administration
        +-- Market-price APIs and background synchronization
        +-- Smart-calendar APIs
        +-- Disease upload, inference, and guidance
        +-- Farmer activity and administrator analytics
        |
        +---------------------> TensorFlow/Keras model
        +---------------------> PostgreSQL
        +---------------------> MSAMB / Agmarknet

Browser JavaScript -----------> Open-Meteo / BigDataCloud
```

### Frontend modules

- `app.html` - farmer SPA shell
- `js/app.js` - routing, authentication gates, and shared interactions
- `js/pages.js` - farmer-facing page rendering
- `js/i18n.js` - static interface translations
- `js/weather.js` - weather and location services
- `js/calendar.js` - crop-calendar interactions
- `js/market-prices.js` - filters, charting, rendering, and PDF export
- `main.css` - responsive design system

### Backend modules

- `app.py` - Flask routes, APIs, authentication, CLI, and admin actions
- `market_price_service.py` - market fetching, parsing, caching, and history
- `market_price_translation.py` - market normalization and localization
- `calendar_service.py` - database-backed crop-calendar construction
- `calendar_localization.py` - calendar language support
- `translation_service.py` - translated database fields
- `analytics_service.py` - farmer activity and admin analytics
- `disease_model_runtime.py` - model warmup and readiness
- `predict.py` - image preprocessing and inference
- `disease_guidance.py` - localized disease recommendations
- `fertilizer_images.py` - product-to-image mapping

### Data storage

PostgreSQL stores users, roles, crops, fertilizers, loans, translations,
calendar profiles, market history, farmer activity, and disease-detection
history.

The repository includes additive schemas for translations, calendar data,
market history, and analytics. A future release should add one versioned
baseline migration for all core tables and seed data.

## 7. Technology stack

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, vanilla JavaScript |
| Web framework | Flask |
| Language | Python |
| Database | PostgreSQL with psycopg2 |
| Machine learning | TensorFlow / Keras |
| Image handling | Pillow and NumPy |
| HTTP integration | requests and Python URL libraries |
| Weather | Open-Meteo |
| Reverse geocoding | BigDataCloud |
| Live market prices | MSAMB |
| Historical market backfill | Agmarknet |
| Authentication | Flask sessions and Werkzeug password hashing |

Python dependencies are listed in `requirements.txt`.

## 8. Project structure

```text
HT-001Farmxcell/
|-- app.py
|-- app.html
|-- index.html
|-- login.html
|-- main.css
|-- requirements.txt
|-- README.md
|-- PROJECT_DETAILS.md
|
|-- analytics_service.py
|-- calendar_service.py
|-- calendar_localization.py
|-- disease_guidance.py
|-- disease_model_runtime.py
|-- fertilizer_images.py
|-- market_price_service.py
|-- market_price_translation.py
|-- predict.py
|-- train_disease_model.py
|-- translation_service.py
|
|-- js/
|-- models/
|-- static/
|-- templates/
|-- docs/
|-- *_schema.sql and *_seed.sql
`-- test_*.py
```

The local `.venv/`, downloaded training datasets, runtime `data/`, `.env` files,
logs, and editor configuration are excluded by `.gitignore`.

## 9. Local setup

### Prerequisites

- Python compatible with `requirements.txt`
- PostgreSQL
- Internet access for live weather and market services

### Install dependencies

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### Configure PostgreSQL and the Flask secret

Do not rely on development defaults outside a local test environment.

```powershell
$env:SECRET_KEY = "replace-with-a-long-random-secret"
$env:DB_HOST = "localhost"
$env:DB_PORT = "5432"
$env:DB_NAME = "AgriHelper"
$env:DB_USER = "postgres"
$env:DB_PASSWORD = "your-postgresql-password"
```

For hosted PostgreSQL:

```powershell
$env:DATABASE_URL = "postgresql://user:password@host:5432/database"
```

Verify the connection:

```powershell
python -m flask --app app check-db
```

### Initialize additive feature schemas

```powershell
python -m flask --app app init-translations
python -m flask --app app seed-crop-translations
python -m flask --app app seed-fertilizer-translations
python -m flask --app app seed-loan-translations
python -m flask --app app init-calendar
python -m flask --app app init-market-history
python -m flask --app app init-analytics
```

### Run the application

```powershell
python -m flask --app app run --debug
```

Open `http://127.0.0.1:5000/` in a browser.

The Flask development server is not intended for public deployment. Production
should use a WSGI server, HTTPS, a reverse proxy, environment-based secrets,
database backups, structured logs, and monitoring.

## 10. Important environment variables

| Variable | Purpose | Default behavior |
|---|---|---|
| `SECRET_KEY` | Flask session signing | Set securely in deployment |
| `DATABASE_URL` | Complete PostgreSQL URL | Overrides individual DB variables |
| `DB_HOST` | PostgreSQL host | `localhost` |
| `DB_PORT` | PostgreSQL port | `5432` |
| `DB_NAME` | PostgreSQL database | `AgriHelper` |
| `DB_USER` | PostgreSQL user | `postgres` |
| `DB_PASSWORD` | PostgreSQL password | Set securely in deployment |
| `SESSION_LIFETIME_DAYS` | Persistent session duration | Long development default |
| `DISEASE_MODEL_PRELOAD` | Background model warmup | Enabled |
| `MARKET_PRICE_CACHE_SECONDS` | Live market cache | `900` seconds |
| `MARKET_PRICE_HISTORY_BACKGROUND_SYNC` | History worker | Enabled |
| `MARKET_PRICE_HISTORY_SYNC_SECONDS` | Sync interval | `3600` seconds; minimum 300 |
| `MARKET_PRICE_HISTORY_INITIAL_DELAY` | Initial worker delay | `30` seconds |

## 11. Useful Flask CLI commands

```powershell
# Database and administrator management
python -m flask --app app check-db
python -m flask --app app list-admins
python -m flask --app app grant-admin user@example.com
python -m flask --app app revoke-admin user@example.com

# Translations and feature tables
python -m flask --app app init-translations
python -m flask --app app seed-crop-translations
python -m flask --app app seed-fertilizer-translations
python -m flask --app app seed-loan-translations
python -m flask --app app init-calendar
python -m flask --app app init-market-history
python -m flask --app app init-analytics

# Market data
python -m flask --app app sync-market-prices
python -m flask --app app backfill-market-prices --from-date 2026-11-01
```

## 12. Main routes and APIs

### Public and authentication

- `/` - farmer SPA or administrator redirect
- `/auth` - login and registration
- `/register`, `/login`, and `/logout` - account session actions
- `/api/language` - update language preference

### Farmer features

- `/user-dashboard` - authenticated dashboard
- `/api/dashboard-data` and `/api/dashboard-stats` - core data and counts
- `/api/disease-model-status` and `/detect-disease` - AI status/inference
- `/api/market-prices` - live and saved market data
- `/api/market-prices/history` - selected historical date
- `/api/market-prices/month-chart` - monthly chart data
- `/api/calendar/options` and `/api/calendar/<crop_id>` - calendar data
- `/api/farmer-activity` - activity tracking

### Administrator features

- `/dashboard` and `/admin/api/analytics` - dashboard and analytics
- `/admin/crops` - crop management
- `/admin/fertilizer` - fertilizer management
- `/admin/loans` - loan management
- `/admin/translations` - translation management

## 13. Testing and verification

Run the included tests with:

```powershell
python -m unittest discover -v -p "test_*.py"
```

On 17 December 2026, all 20 tests passed. They cover:

- Localized disease guidance and safe fertilizer wording
- Fertilizer image mapping and fallback assets
- Guest access, sessions, and logout behavior
- MSAMB and Agmarknet normalization
- Market-history merging, deduplication, and multilingual aliases

This focused unit suite does not replace end-to-end, accessibility, load,
browser, security, or field-model testing.

## 14. Security and production considerations

Existing controls include password hashing, HTTP-only SameSite cookies, role
checks, parameterized SQL in reviewed routes, upload limits, and stale market
data handling.

Before public production use:

1. Remove insecure fallback secrets and fail startup when secrets are missing.
2. Add CSRF protection to state-changing forms and POST APIs.
3. Use HTTPS-only secure cookies and a shorter production session lifetime.
4. Add rate limiting for authentication, APIs, and image uploads.
5. Validate uploaded image content and define privacy/retention rules.
6. Add complete versioned database migrations and seed data.
7. Pin dependencies and run tests in CI.
8. Add health checks, structured logs, backups, and monitoring.
9. Review accessibility and low-bandwidth behavior on real devices.
10. Validate disease detection with representative field images and per-class
    precision/recall metrics.

## 15. Recommended roadmap

### Phase 1 - Reproducible foundation

- Add baseline database migrations and locked dependencies
- Validate required environment variables on startup
- Add continuous integration
- Keep all documentation synchronized with the code

### Phase 2 - Secure pilot

- Add CSRF protection and rate limiting
- Use production WSGI and HTTPS configuration
- Add backup and recovery procedures
- Complete accessibility and mobile testing
- Run a supervised farmer/advisor pilot

### Phase 3 - Evidence-led scale

- Evaluate the disease model on field images
- Establish expert review for agronomic and financial content
- Improve offline and low-bandwidth support
- Add monitoring and source-availability alerts
- Measure farmer outcomes before expanding regions

## 16. Documentation and project report

The repository includes an eight-page project report:

- `docs/AgriHelper_Project_Information.pdf`

Its editable source and generator are also included:

- `docs/AgriHelper_Project_Information.html`
- `docs/generate_project_pdf.py`

Disease-guidance sourcing notes are maintained in:

- `DISEASE_GUIDANCE_SOURCES.md`

## 17. Disclaimer

AgriHelper provides information and decision support. Weather and market data
depend on third-party services and may be delayed or unavailable. Disease
predictions are probabilistic and are not a confirmed diagnosis. Loan terms,
eligibility, prices, and agronomic recommendations must be verified with the
official source or a qualified local expert.

---

**AgriHelper - Cultivating tomorrow with practical, accessible farm information.**
