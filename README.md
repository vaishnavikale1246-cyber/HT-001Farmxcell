# AgriHelper – Smart Crop & Farming Assistant

A comprehensive digital platform designed to empower farmers with data-driven agricultural decision-making tools.

## 🌟 Problem Statement

Farmers face multiple challenges in making informed agricultural decisions:

- **Lack of accurate crop information** – Uncertainty about which crops are suitable for their soil and season
- **Difficulty in fertilizer selection** – Improper usage reduces crop yield or increases costs
- **Unpredictable weather conditions** – Rain, drought, or temperature changes affecting crop health
- **Limited access to financial assistance** – Difficulty investing in seeds, equipment, or fertilizers

Most farmers rely on traditional methods or scattered information sources, leading to inefficiencies, low productivity, and financial loss. There is a need for a single, easy-to-use digital platform that provides reliable guidance.

## Proposed Solution

AgriHelper is a comprehensive web-based platform that assists farmers with:

### 1. Crop Information Module
- Detailed crop database with growing conditions, seasons, and soil requirements
- Search and filter functionality by crop type (Cereal, Vegetable, Pulse)
- Growth duration, water requirements, and expected yield information
- Common diseases and best practices for each crop
- Crop-specific guides for wheat, maize, soybean, sugarcane, and tomato

### 2. Fertilizer Guidance Module
- Recommendations for common fertilizers (Urea, DAP)
- Nutrient composition and dosage guidelines
- Application timing and methods (broadcasting, band placement, fertigation, foliar spray)
- Crop-specific fertilizer pairing suggestions
- Interactive accordion-based learning interface

### 3. Weather Update Module
- **Live weather data** powered by OpenWeatherMap API
- Real-time current conditions (temperature, humidity, wind, pressure)
- 5-day forecast for planning agricultural activities
- Hourly weather updates
- **Smart agricultural alerts** based on weather conditions:
  - Rainfall warnings for irrigation planning
  - Temperature alerts for crop protection
  - Humidity monitoring for disease risk
  - Wind speed alerts for spraying activities
  - Pest activity predictions
- Location-based weather search
- GPS location support (use current location)
- Weather tips for farmers
- Remembers last searched location

### 4. Loan & Financial Support Module
- Government loan schemes database (KCC, PMFBY)
- Search and filter by loan type and region
- Interest rates, maximum loan amounts, and benefits
- Helps farmers plan investments for seeds, fertilizers, and equipment

### 5. Daily Market Price Module
- Live crop prices from the Maharashtra State Agricultural Marketing Board (MSAMB)
- Date, crop name, and market committee filters
- Arrivals plus minimum, maximum, and average prices in the reported unit
- Market records follow the user language, including complete English names for MSAMB crops, markets, grades, and units
- A persistent 15-minute server cache; an expired cache is refreshed from MSAMB before it is shown, with the last good report used only during a source outage
- A manual **Refresh live prices** action, remembered local-market filter, market autocomplete, compressed responses, and incremental table rendering
- Optional `MARKET_PRICE_CACHE_SECONDS` environment variable to change the cache duration
- PostgreSQL history snapshots are refreshed hourly while Flask is running; each report date is replaced transactionally so repeat runs do not create duplicates
- `MARKET_PRICE_HISTORY_SYNC_SECONDS` changes the background interval (minimum 300 seconds); set `MARKET_PRICE_HISTORY_BACKGROUND_SYNC=0` to disable the worker
- The market page lists up to 60 stored report dates from PostgreSQL; `MARKET_PRICE_HISTORY_DATES` can change that archive window
- Older SQL dates are lazy-loaded only when selected, keeping the initial page fast; by default only two dates are included in the first response, and `MARKET_PRICE_LOADED_HISTORY_DATES` can change that

Initialize or upgrade the history table once:

```powershell
.\.venv\Scripts\python.exe -m flask --app app init-market-history
```

Run an immediate live sync manually (this is also suitable for Windows Task Scheduler):

```powershell
.\.venv\Scripts\python.exe -m flask --app app sync-market-prices
```

Backfill missing Maharashtra market dates from Agmarknet (existing dates are
preserved, so richer MSAMB snapshots are not overwritten):

```powershell
.\.venv\Scripts\python.exe -m flask --app app backfill-market-prices --from-date 2026-11-01
```

Agmarknet's public market-detail history provides arrivals and modal price but
not daily minimum/maximum price. Those two fields remain blank for backfilled
rows instead of being estimated.

## Expected Impact

- ✅ Improved crop productivity and yield
- ✅ Reduced crop loss due to incorrect fertilizer use or weather surprises
- ✅ Empowerment of farmers through digital knowledge
- ✅ Easier access to financial support for sustainable farming
- ✅ Data-driven and reliable agricultural decision-making

## Technology Stack

- **Architecture**: Single Page Application (SPA)
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **APIs**: OpenWeatherMap for weather and MSAMB for daily Maharashtra market prices
- **Routing**: Client-side router
- **Storage**: LocalStorage (for user authentication)
- **Design**: Responsive, mobile-first approach
- **No Dependencies**: Pure vanilla JS, no frameworks required

## Features

### User Authentication
- Login and registration system
- Password recovery functionality
- Session management with localStorage

### Responsive Design
- Mobile-friendly interface
- Consistent green-themed design system
- Card-based layouts for easy navigation
- Sticky navigation bars

### Interactive Elements
- Search functionality across all modules
- Category filtering for crops and loans
- Accordion-based information display
- Dynamic content filtering

## Architecture

### Professional SPA Design
AgriHelper is built as a modern Single Page Application with:
- **One HTML file** - Professional entry point
- **Modular JavaScript** - Organized, maintainable code
- **Client-side routing** - Smooth navigation without page reloads
- **Component-based** - Reusable templates and logic

### Key Modules
- **Router** - Handles navigation and URL management
- **Auth Manager** - User authentication and session management
- **Content Manager** - Dynamic content rendering and event handling
- **Data Store** - Centralized data management for crops and loans
- **Page Templates** - Modular page components

## Getting Started

### PostgreSQL database connection

AgriHelper uses PostgreSQL through `psycopg2`. The default local connection is:

- Host: `localhost`
- Port: `5432`
- Database: `AgriHelper`
- User: `postgres`

You can override the connection without editing `app.py` by setting environment
variables before starting Flask:

```powershell
$env:DB_HOST = "localhost"
$env:DB_PORT = "5432"
$env:DB_NAME = "AgriHelper"
$env:DB_USER = "postgres"
$env:DB_PASSWORD = "your-postgresql-password"
.\.venv\Scripts\python.exe -m flask --app app run --debug
```

For a hosted PostgreSQL database, set its complete connection string instead:

```powershell
$env:DATABASE_URL = "postgresql://user:password@host:5432/database"
```

Verify the connection and available tables with:

```powershell
.\.venv\Scripts\python.exe -m flask --app app check-db
```

### Plant disease model

The disease classifier is trained from the 38-class color-image collection in
the [PlantVillage dataset](https://github.com/spMohanty/PlantVillage-Dataset).
The downloaded images live under `data/` and are intentionally excluded from
Git; the trained model and `models/disease_classes.json` are the runtime
artifacts used by the website.

To retrain after downloading the dataset:

```powershell
.\.venv\Scripts\python.exe -u train_disease_model.py
```

PlantVillage contains controlled-background leaf images. Treat predictions as
guidance and confirm serious field problems with a local agricultural expert.

The Flask worker preloads and traces the disease model in a background thread
when the application starts. This removes TensorFlow/model initialization from
the farmer's upload request; the readiness state is available to authenticated
clients at `/api/disease-model-status`. Set `DISEASE_MODEL_PRELOAD=0` only for
maintenance commands that must avoid loading TensorFlow.

Each prediction is enriched by `disease_guidance.py` with localized symptoms,
causes, prevention, and conservative nutrient support. Fertilizer cards appear
only for conditional, test-guided cases; fertilizer is never presented as a
cure for fungal, bacterial, viral, or mite damage. See
`DISEASE_GUIDANCE_SOURCES.md` for the maintenance and sourcing notes.

### Quick Start
1. Clone the repository:
```bash
git clone https://github.com/yourusername/AgriHelper.git
cd AgriHelper
```

2. Open `app.html` in your web browser
   - Or use a local server for better experience:
   ```bash
   # Using Python
   python -m http.server 8000
   
   # Using Node.js
   npx serve
   ```

3. Navigate to `http://localhost:8000/app.html`

### Project Structure
```
AgriHelper/
├── app.html              # Main application (SPA)
├── css/
│   └── main.css         # Consolidated styles
├── js/
│   ├── app.js           # Core logic & router
│   ├── pages.js         # Page templates
│   └── data.js          # Data store
├── assets/              # Images & media
└── data/                # Additional data
```

See [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) for detailed architecture information.

## Usage

### For Farmers
1. **Register/Login** to access personalized features
2. **Browse Crops** to find suitable options for your region
3. **Check Fertilizers** for proper application guidance
4. **Monitor Weather** to plan farming activities
5. **Explore Loans** to find financial support options

### Navigation
- Home: Overview of all features
- Crop Info: Detailed crop database
- Fertilizer: Application guides and recommendations
- Gov Loans: Financial assistance schemes
- Weather: Real-time updates and forecasts

## Future Enhancements

- Backend integration for dynamic data
- ~~Real-time weather API integration~~ ✅ **DONE!**
- Soil testing recommendations
- Pest and disease detection using AI
- Multi-language support for regional farmers
- Mobile app version
- Community forum for farmer discussions
- Expert consultation booking system
- SMS alerts for weather warnings
- Offline mode with Progressive Web App (PWA)

## 📚 Documentation

This project includes comprehensive documentation:

- **[QUICKSTART.md](QUICKSTART.md)** - Get started in 2 minutes
- **[WEATHER_API_SETUP.md](WEATHER_API_SETUP.md)** - Setup live weather API
- **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** - Architecture and code organization
- **[MIGRATION_GUIDE.md](MIGRATION_GUIDE.md)** - Old vs new structure comparison
- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Deploy to production
- **[HACKATHON_GUIDE.md](HACKATHON_GUIDE.md)** - Presentation and demo guide
- **[SUMMARY.md](SUMMARY.md)** - Project transformation overview
- **[DOCS_INDEX.md](DOCS_INDEX.md)** - Complete documentation index

## Contributing

This is a hackathon project. Contributions and suggestions are welcome!

## Team

Project developed for hackathon: HT-001Farmxcell

## License

This project is open source and available for educational purposes.

---

**AgriHelper** – Cultivating Tomorrow, Today 🌱
