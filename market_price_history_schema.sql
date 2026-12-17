CREATE TABLE IF NOT EXISTS market_price_history (
    id SERIAL PRIMARY KEY,
    price_date DATE NOT NULL,
    crop VARCHAR(100) NOT NULL,
    market_committee VARCHAR(150),
    variety_grade VARCHAR(150),
    unit VARCHAR(50),
    arrivals NUMERIC(12,2),
    minimum_price NUMERIC(12,2),
    maximum_price NUMERIC(12,2),
    average_price NUMERIC(12,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_market_price_history_date_crop
    ON market_price_history (price_date DESC, crop);

CREATE INDEX IF NOT EXISTS idx_market_price_history_market
    ON market_price_history (market_committee);
