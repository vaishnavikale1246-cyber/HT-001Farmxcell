// Daily crop prices published by the Maharashtra State Agricultural Marketing Board.
const MarketPriceController = {
    records: [],
    reportDates: [],
    latestDate: '',
    stale: false,
    loadedAt: 0,
    loadedLanguage: '',
    forceRefreshNext: false,
    cacheDuration: 60 * 1000,
    localMarketStorageKey: 'agrihelperLocalMarket',
    pageSize: 60,
    visibleLimit: 60,
    monthChartCrops: [],
    monthChartMarkets: [],
    monthChartLanguage: '',
    monthChartRange: null,
    activeDate: '',

    async init() {
        const page = document.querySelector('.market-price-page');
        if (!page) return;

        const status = document.getElementById('marketPriceStatus');
        const refreshButton = document.getElementById('refreshMarketPrices');
        const selectedLanguage = window.AgriI18n.current || 'en';
        const forceRefresh = this.forceRefreshNext;
        this.forceRefreshNext = false;

        refreshButton.addEventListener('click', () => {
            this.forceRefreshNext = true;
            this.loadedAt = 0;
            this.records = [];
            this.monthChartCrops = [];
            this.monthChartMarkets = [];
            this.monthChartLanguage = '';
            refreshButton.disabled = true;
            refreshButton.textContent = window.AgriI18n.t('market.refreshing');
            contentManager.render(Pages.marketPrices());
        });

        if (
            !forceRefresh
            && this.records.length
            && this.loadedLanguage === selectedLanguage
            && Date.now() - this.loadedAt < this.cacheDuration
        ) {
            this.showData(status);
            return;
        }

        try {
            refreshButton.disabled = true;
            if (forceRefresh) {
                refreshButton.textContent = window.AgriI18n.t('market.refreshing');
            }
            const query = new URLSearchParams({ language: selectedLanguage });
            if (forceRefresh) query.set('fresh', '1');
            const response = await fetch(`/api/market-prices?${query.toString()}`, {
                headers: { 'Accept': 'application/json' },
                cache: 'no-store'
            });
            const data = await response.json().catch(() => ({}));
            if (!response.ok) {
                throw new Error(window.AgriI18n.t('market.error'));
            }
            if (!page.isConnected) return;

            this.records = Array.isArray(data.prices) ? data.prices : [];
            this.reportDates = data.reportDates || [];
            this.latestDate = data.latestDate || data.reportDates?.[0] || '';
            this.stale = Boolean(data.stale);
            this.loadedAt = Date.now();
            this.loadedLanguage = data.language || selectedLanguage;
            this.showData(status);
        } catch (error) {
            if (!page.isConnected) return;
            status.hidden = false;
            status.classList.add('error');
            status.innerHTML = '';
            const message = document.createElement('span');
            message.textContent = error.message || window.AgriI18n.t('market.error');
            status.append(message);
            const retry = document.createElement('button');
            retry.type = 'button';
            retry.className = 'market-retry-btn';
            retry.textContent = window.AgriI18n.t('market.retry');
            retry.addEventListener('click', () => {
                contentManager.render(Pages.marketPrices());
            });
            status.append(retry);
        } finally {
            if (page.isConnected) {
                refreshButton.disabled = false;
                refreshButton.textContent = window.AgriI18n.t('market.refresh');
            }
        }
    },

    showData(status) {
        this.visibleLimit = this.pageSize;
        this.populateDateFilter(this.reportDates);
        this.populateMarketSuggestions(this.latestDate);
        this.restoreLocalMarket();
        this.enableFilters();
        this.attachFilters();
        this.render();
        this.initMonthChart();

        document.getElementById('marketPriceSummary').hidden = false;
        document.getElementById('marketPriceResults').hidden = false;
        document.getElementById('marketStaleNotice').hidden = !this.stale;
        status.hidden = true;
    },

    populateDateFilter(reportDates) {
        const input = document.getElementById('marketDateFilter');
        const sortedDates = [...reportDates].filter(Boolean).sort();
        input.min = sortedDates[0] || '';
        input.max = sortedDates.at(-1) || this.latestDate;
        input.value = this.latestDate;
        this.activeDate = this.latestDate;
    },

    populateMarketSuggestions(reportDate) {
        const datalist = document.getElementById('marketCommitteeSuggestions');
        if (!datalist) return;
        const markets = [...new Set(this.records
            .filter(item => item.date === reportDate && item.market)
            .map(item => item.market))]
            .sort((left, right) => left.localeCompare(right, this.locale()));
        datalist.replaceChildren(...markets.map(value => {
            const option = document.createElement('option');
            option.value = value;
            return option;
        }));
    },

    restoreLocalMarket() {
        try {
            const storageKey = `${this.localMarketStorageKey}:${window.AgriI18n.current || 'en'}`;
            const savedMarket = localStorage.getItem(storageKey);
            const input = document.getElementById('marketCommitteeFilter');
            if (savedMarket && input) input.value = savedMarket;
        } catch (_error) {
            // The price page still works when browser storage is unavailable.
        }
    },

    saveLocalMarket(value) {
        try {
            const storageKey = `${this.localMarketStorageKey}:${window.AgriI18n.current || 'en'}`;
            const market = String(value || '').trim();
            if (market) localStorage.setItem(storageKey, market);
            else localStorage.removeItem(storageKey);
        } catch (_error) {
            // Browser privacy settings can disable localStorage.
        }
    },

    async selectHistoryDate(reportDate) {
        const dateFilter = document.getElementById('marketDateFilter');
        const previousDate = this.activeDate || this.latestDate;
        let loaded = true;
        if (!this.records.some(item => item.date === reportDate)) {
            try {
                dateFilter.disabled = true;
                const language = window.AgriI18n.current || 'en';
                const query = new URLSearchParams({ date: reportDate, language });
                const response = await fetch(`/api/market-prices/history?${query.toString()}`, {
                    headers: { 'Accept': 'application/json' },
                    cache: 'no-store'
                });
                const data = await response.json().catch(() => ({}));
                if (!response.ok) {
                    throw new Error(data.error || window.AgriI18n.t('market.error'));
                }
                const historicalRecords = Array.isArray(data.prices) ? data.prices : [];
                this.records = this.records
                    .filter(item => item.date !== reportDate)
                    .concat(historicalRecords);
                const status = document.getElementById('marketPriceStatus');
                status.classList.remove('error');
                status.hidden = true;
            } catch (error) {
                loaded = false;
                dateFilter.value = previousDate;
                const status = document.getElementById('marketPriceStatus');
                status.hidden = false;
                status.classList.add('error');
                status.textContent = error.message || window.AgriI18n.t('market.error');
            } finally {
                dateFilter.disabled = false;
            }
        }
        if (!loaded) return;
        this.activeDate = reportDate;
        this.populateMarketSuggestions(reportDate);
        this.render(true);
    },

    enableFilters() {
        ['marketDateFilter', 'marketCropFilter', 'marketCommitteeFilter', 'clearMarketFilters', 'downloadMarketPricesPdf']
            .forEach(id => { document.getElementById(id).disabled = false; });
    },

    attachFilters() {
        const date = document.getElementById('marketDateFilter');
        const crop = document.getElementById('marketCropFilter');
        const market = document.getElementById('marketCommitteeFilter');
        const clear = document.getElementById('clearMarketFilters');
        const loadMore = document.getElementById('loadMoreMarketPrices');
        const downloadPdf = document.getElementById('downloadMarketPricesPdf');
        let timer;
        const delayedRender = () => {
            window.clearTimeout(timer);
            timer = window.setTimeout(() => this.render(true), 120);
        };

        date.addEventListener('change', () => this.selectHistoryDate(date.value));
        crop.addEventListener('input', delayedRender);
        market.addEventListener('input', delayedRender);
        market.addEventListener('change', () => this.saveLocalMarket(market.value));
        market.addEventListener('blur', () => this.saveLocalMarket(market.value));
        clear.addEventListener('click', () => {
            date.value = this.latestDate;
            this.activeDate = this.latestDate;
            crop.value = '';
            market.value = '';
            this.saveLocalMarket('');
            this.populateMarketSuggestions(this.latestDate);
            this.render(true);
            crop.focus();
        });
        loadMore.addEventListener('click', () => {
            this.visibleLimit += this.pageSize;
            this.render();
        });
        downloadPdf.addEventListener('click', () => this.downloadPdf());
    },

    downloadPdf() {
        const records = this.filteredRecords();
        if (!records.length) return;

        const button = document.getElementById('downloadMarketPricesPdf');
        const selectedDate = document.getElementById('marketDateFilter')?.value || this.latestDate;
        const cropFilter = document.getElementById('marketCropFilter')?.value.trim() || '';
        const marketFilter = document.getElementById('marketCommitteeFilter')?.value.trim() || '';
        const labels = [
            'market.date', 'market.crop', 'market.market', 'market.variety', 'market.unit',
            'market.arrivals', 'market.minimum', 'market.maximum', 'market.average'
        ].map(key => window.AgriI18n.t(key));
        const escapeHtml = value => String(value ?? '--')
            .replaceAll('&', '&amp;')
            .replaceAll('<', '&lt;')
            .replaceAll('>', '&gt;')
            .replaceAll('"', '&quot;')
            .replaceAll("'", '&#039;');
        const rowHtml = records.map(item => {
            const values = [
                item.displayDate || this.formatDate(item.date), item.crop, item.market,
                item.variety, item.unit, this.formatNumber(item.arrivals),
                this.formatPrice(item.minimumPrice), this.formatPrice(item.maximumPrice),
                this.formatPrice(item.averagePrice)
            ];
            return `<tr>${values.map(value => `<td>${escapeHtml(value)}</td>`).join('')}</tr>`;
        }).join('');
        const filterDetails = [
            `${window.AgriI18n.t('market.selectedDate')}: ${this.formatDate(selectedDate)}`,
            cropFilter ? `${window.AgriI18n.t('market.crop')}: ${cropFilter}` : '',
            marketFilter ? `${window.AgriI18n.t('market.market')}: ${marketFilter}` : '',
            `${window.AgriI18n.t('market.entries')}: ${this.formatNumber(records.length)}`
        ].filter(Boolean).map(escapeHtml).join(' &nbsp; | &nbsp; ');
        const reportTitle = escapeHtml(window.AgriI18n.t('market.pdfTitle'));
        const printWindow = window.open('', '_blank');

        if (!printWindow) {
            window.alert(window.AgriI18n.t('market.pdfPopupBlocked'));
            return;
        }

        button.disabled = true;
        button.textContent = window.AgriI18n.t('market.preparingPdf');
        printWindow.document.open();
        printWindow.document.write(`<!doctype html>
            <html lang="${escapeHtml(window.AgriI18n.current || 'en')}">
            <head>
                <meta charset="utf-8">
                <title>${reportTitle} - ${escapeHtml(selectedDate)}</title>
                <style>
                    @page { size: A4 landscape; margin: 10mm; }
                    * { box-sizing: border-box; }
                    body { margin: 0; color: #1f2d24; font-family: "Noto Sans Devanagari", "Nirmala UI", Arial, sans-serif; font-size: 8pt; }
                    h1 { margin: 0 0 5px; color: #1b5e20; font-size: 18pt; }
                    .meta { margin-bottom: 12px; color: #455a4a; font-size: 9pt; }
                    table { width: 100%; border-collapse: collapse; table-layout: fixed; }
                    th, td { padding: 5px 4px; border: 1px solid #b8c8bb; overflow-wrap: anywhere; vertical-align: top; }
                    th { color: #fff; background: #2e7d32; text-align: left; font-size: 7.5pt; }
                    tr:nth-child(even) td { background: #f1f8f2; }
                    th:nth-child(1), td:nth-child(1) { width: 9%; }
                    th:nth-child(2), td:nth-child(2) { width: 10%; }
                    th:nth-child(3), td:nth-child(3) { width: 15%; }
                    th:nth-child(4), td:nth-child(4) { width: 13%; }
                    th:nth-child(5), td:nth-child(5) { width: 9%; }
                    thead { display: table-header-group; }
                    tr { break-inside: avoid; }
                </style>
            </head>
            <body>
                <h1>${reportTitle}</h1>
                <div class="meta">${filterDetails}</div>
                <table>
                    <thead><tr>${labels.map(label => `<th>${escapeHtml(label)}</th>`).join('')}</tr></thead>
                    <tbody>${rowHtml}</tbody>
                </table>
            </body></html>`);
        printWindow.document.close();

        const finish = () => {
            button.disabled = false;
            button.textContent = window.AgriI18n.t('market.downloadPdf');
        };
        printWindow.addEventListener('afterprint', finish, { once: true });
        window.setTimeout(() => {
            printWindow.focus();
            printWindow.print();
            finish();
        }, 350);
    },

    filteredRecords() {
        const selectedDate = document.getElementById('marketDateFilter')?.value || this.latestDate;
        const cropQuery = document.getElementById('marketCropFilter')?.value.trim().toLocaleLowerCase() || '';
        const marketQuery = document.getElementById('marketCommitteeFilter')?.value.trim().toLocaleLowerCase() || '';
        return this.records.filter(item => (
            item.date === selectedDate
            && String(item.crop || '').toLocaleLowerCase().includes(cropQuery)
            && String(item.market || '').toLocaleLowerCase().includes(marketQuery)
        ));
    },

    render(resetLimit = false) {
        const rows = document.getElementById('marketPriceRows');
        if (!rows) return;
        const selectedDate = document.getElementById('marketDateFilter')?.value || this.latestDate;
        const records = this.filteredRecords();
        if (resetLimit) this.visibleLimit = this.pageSize;
        const visibleRecords = records.slice(0, this.visibleLimit);
        const fragment = document.createDocumentFragment();
        const labels = [
            'market.date', 'market.crop', 'market.market', 'market.variety', 'market.unit',
            'market.arrivals', 'market.minimum', 'market.maximum', 'market.average'
        ].map(key => window.AgriI18n.t(key));

        visibleRecords.forEach(item => {
            const row = document.createElement('tr');
            const values = [
                item.displayDate || this.formatDate(item.date), item.crop, item.market,
                item.variety, item.unit, this.formatNumber(item.arrivals),
                this.formatPrice(item.minimumPrice), this.formatPrice(item.maximumPrice),
                this.formatPrice(item.averagePrice)
            ];
            values.forEach((value, index) => {
                const cell = document.createElement('td');
                cell.dataset.label = labels[index];
                cell.textContent = value ?? '--';
                if (index >= 5) cell.classList.add('number-column');
                if (index === 8) cell.classList.add('average-column');
                row.append(cell);
            });
            fragment.append(row);
        });
        rows.replaceChildren(fragment);

        const selectedDateRecords = this.records.filter(item => (
            item.date === selectedDate
        ));
        document.getElementById('marketLatestDate').textContent = this.formatDate(this.latestDate);
        document.getElementById('marketEntryCount').textContent = this.formatNumber(selectedDateRecords.length);
        document.getElementById('marketCropCount').textContent = this.formatNumber(new Set(selectedDateRecords.map(item => item.crop)).size);
        document.getElementById('marketCommitteeCount').textContent = this.formatNumber(new Set(selectedDateRecords.map(item => item.market)).size);
        document.getElementById('marketResultCount').textContent = [
            `${window.AgriI18n.t('market.selectedDate')}: ${this.formatDate(selectedDate)} ·`,
            window.AgriI18n.t('market.showing'),
            this.formatNumber(visibleRecords.length),
            window.AgriI18n.t('market.of'),
            this.formatNumber(records.length)
        ].join(' ');

        document.querySelector('.market-price-table-wrap').hidden = records.length === 0;
        document.getElementById('marketPriceEmpty').hidden = records.length !== 0;
        document.getElementById('loadMoreMarketPrices').hidden = visibleRecords.length >= records.length;
        document.getElementById('downloadMarketPricesPdf').disabled = records.length === 0;
    },

    async initMonthChart() {
        const section = document.getElementById('marketMonthChartSection');
        const cropSelect = document.getElementById('marketChartCrop');
        const marketSelect = document.getElementById('marketChartCommittee');
        const status = document.getElementById('marketChartStatus');
        if (!section || !cropSelect || !marketSelect || !status) return;

        section.hidden = false;
        cropSelect.addEventListener('change', () => {
            this.populateMonthChartMarkets(marketSelect, [], '');
            if (cropSelect.value) this.loadMonthChart(cropSelect.value, '__all__');
            else {
                document.getElementById('marketChartPlot').hidden = true;
                status.hidden = false;
                status.classList.remove('error');
                status.textContent = window.AgriI18n.t('market.chartSelectPrompt');
            }
        });
        marketSelect.addEventListener('change', () => {
            if (cropSelect.value && marketSelect.value) {
                this.loadMonthChart(cropSelect.value, marketSelect.value);
            }
        });

        const language = window.AgriI18n.current || 'en';
        if (this.monthChartCrops.length && this.monthChartLanguage === language) {
            this.populateMonthChartCrops(cropSelect, this.monthChartCrops);
            this.renderMonthChartPeriod(this.monthChartRange);
            return;
        }

        try {
            cropSelect.disabled = true;
            status.hidden = false;
            status.classList.remove('error');
            status.textContent = window.AgriI18n.t('market.chartLoadingCrops');
            const query = new URLSearchParams({ language });
            const response = await fetch(`/api/market-prices/month-chart?${query.toString()}`, {
                headers: { 'Accept': 'application/json' },
                cache: 'no-store'
            });
            const data = await response.json().catch(() => ({}));
            if (!response.ok) throw new Error(data.error || window.AgriI18n.t('market.chartError'));
            if (!section.isConnected) return;

            this.monthChartCrops = Array.isArray(data.crops) ? data.crops : [];
            this.monthChartLanguage = data.language || language;
            this.monthChartRange = { startDate: data.startDate, endDate: data.endDate };
            this.populateMonthChartCrops(cropSelect, this.monthChartCrops);
            this.renderMonthChartPeriod(this.monthChartRange);
            status.textContent = this.monthChartCrops.length
                ? window.AgriI18n.t('market.chartSelectPrompt')
                : window.AgriI18n.t('market.chartNoCrops');
        } catch (error) {
            if (!section.isConnected) return;
            status.classList.add('error');
            status.textContent = error.message || window.AgriI18n.t('market.chartError');
        }
    },

    populateMonthChartCrops(select, crops) {
        const placeholder = document.createElement('option');
        placeholder.value = '';
        placeholder.textContent = window.AgriI18n.t('market.chartCropPlaceholder');
        select.replaceChildren(placeholder, ...crops.map(crop => {
            const option = document.createElement('option');
            option.value = crop.value;
            option.textContent = crop.label;
            return option;
        }));
        select.disabled = crops.length === 0;
    },

    populateMonthChartMarkets(select, markets, selectedMarket = '__all__') {
        if (!markets.length) {
            const placeholder = document.createElement('option');
            placeholder.value = '';
            placeholder.textContent = window.AgriI18n.t('market.chartMarketPlaceholder');
            select.replaceChildren(placeholder);
            select.disabled = true;
            this.monthChartMarkets = [];
            return;
        }

        const allMarkets = document.createElement('option');
        allMarkets.value = '__all__';
        allMarkets.textContent = window.AgriI18n.t('market.chartAllMarkets');
        const options = markets.map(market => {
            const option = document.createElement('option');
            option.value = market.value;
            option.textContent = market.label;
            return option;
        });
        select.replaceChildren(allMarkets, ...options);
        select.value = selectedMarket || '__all__';
        select.disabled = false;
        this.monthChartMarkets = markets;
    },

    renderMonthChartPeriod(range) {
        const period = document.getElementById('marketChartPeriod');
        if (!period || !range?.startDate || !range?.endDate) return;
        const unit = range.unit
            ? ` · ${window.AgriI18n.t('market.chartUnit')}: ${range.unit}`
            : '';
        period.textContent = `${window.AgriI18n.t('market.chartPeriod')}: ${this.formatDate(range.startDate)} – ${this.formatDate(range.endDate)}${unit}`;
    },

    async loadMonthChart(crop, market = '__all__') {
        const section = document.getElementById('marketMonthChartSection');
        const cropSelect = document.getElementById('marketChartCrop');
        const marketSelect = document.getElementById('marketChartCommittee');
        const status = document.getElementById('marketChartStatus');
        const plot = document.getElementById('marketChartPlot');
        if (!section || !cropSelect || !marketSelect || !status || !plot) return;

        try {
            cropSelect.disabled = true;
            marketSelect.disabled = true;
            plot.hidden = true;
            status.hidden = false;
            status.classList.remove('error');
            status.textContent = window.AgriI18n.t('market.chartLoading');
            const query = new URLSearchParams({
                crop,
                language: window.AgriI18n.current || 'en'
            });
            if (market && market !== '__all__') query.set('market', market);
            const response = await fetch(`/api/market-prices/month-chart?${query.toString()}`, {
                headers: { 'Accept': 'application/json' },
                cache: 'no-store'
            });
            const data = await response.json().catch(() => ({}));
            if (!response.ok) throw new Error(data.error || window.AgriI18n.t('market.chartError'));
            if (!section.isConnected || cropSelect.value !== crop) return;

            this.populateMonthChartMarkets(
                marketSelect,
                Array.isArray(data.marketOptions) ? data.marketOptions : [],
                data.selectedMarket || '__all__'
            );
            this.renderMonthChart(data);
        } catch (error) {
            if (!section.isConnected) return;
            status.classList.add('error');
            status.textContent = error.message || window.AgriI18n.t('market.chartError');
        } finally {
            if (section.isConnected) {
                cropSelect.disabled = this.monthChartCrops.length === 0;
                marketSelect.disabled = this.monthChartMarkets.length === 0;
            }
        }
    },

    renderMonthChart(data) {
        const svg = document.getElementById('marketLineChart');
        const legend = document.getElementById('marketChartLegend');
        const limitNotice = document.getElementById('marketChartLimitNotice');
        const pointDetails = document.getElementById('marketChartPointDetails');
        const status = document.getElementById('marketChartStatus');
        const plot = document.getElementById('marketChartPlot');
        const markets = Array.isArray(data.markets) ? data.markets : [];
        this.renderMonthChartPeriod(data);
        pointDetails.hidden = true;
        pointDetails.replaceChildren();

        if (!markets.length || !markets.some(item => item.points?.length)) {
            svg.replaceChildren();
            legend.replaceChildren();
            plot.hidden = true;
            status.hidden = false;
            status.textContent = window.AgriI18n.t('market.chartNoData');
            return;
        }

        const dates = this.chartDates(data.startDate, data.endDate);
        const dateIndexes = new Map(dates.map((value, index) => [value, index]));
        const allPoints = markets.flatMap(item => item.points || []);
        const highestPrice = Math.max(...allPoints.map(item => Number(item.maximumPrice || item.averagePrice || 0)));
        const axisMaximum = this.chartAxisMaximum(highestPrice);
        const width = Math.max(780, Math.min(dates.length * 42, 6000));
        const height = 440;
        const margin = { top: 24, right: 30, bottom: 62, left: 88 };
        const plotWidth = width - margin.left - margin.right;
        const plotHeight = height - margin.top - margin.bottom;
        const svgNamespace = 'http://www.w3.org/2000/svg';
        const createSvg = (name, attributes = {}) => {
            const element = document.createElementNS(svgNamespace, name);
            Object.entries(attributes).forEach(([key, value]) => element.setAttribute(key, value));
            return element;
        };
        const xPosition = date => {
            const index = dateIndexes.get(date) ?? 0;
            return margin.left + (dates.length <= 1 ? 0 : (index / (dates.length - 1)) * plotWidth);
        };
        const yPosition = price => margin.top + plotHeight - (Number(price) / axisMaximum) * plotHeight;

        svg.setAttribute('viewBox', `0 0 ${width} ${height}`);
        svg.style.minWidth = `${width}px`;
        svg.setAttribute('aria-label', `${data.cropLabel || ''} ${window.AgriI18n.t('market.chartAriaLabel')}`.trim());
        const svgFragment = document.createDocumentFragment();

        for (let index = 0; index <= 4; index += 1) {
            const value = (axisMaximum / 4) * index;
            const y = yPosition(value);
            svgFragment.append(createSvg('line', {
                x1: margin.left, y1: y, x2: width - margin.right, y2: y,
                class: 'market-line-grid'
            }));
            const label = createSvg('text', {
                x: margin.left - 12, y: y + 4,
                class: 'market-line-axis-text', 'text-anchor': 'end'
            });
            label.textContent = this.formatCompactPrice(value);
            svgFragment.append(label);
        }

        const xTickIndexes = new Set();
        const xTickCount = Math.min(7, dates.length);
        for (let index = 0; index < xTickCount; index += 1) {
            xTickIndexes.add(Math.round((index / Math.max(1, xTickCount - 1)) * (dates.length - 1)));
        }
        xTickIndexes.forEach(index => {
            const date = dates[index];
            const x = xPosition(date);
            svgFragment.append(createSvg('line', {
                x1: x, y1: margin.top, x2: x, y2: margin.top + plotHeight,
                class: 'market-line-grid market-line-grid-vertical'
            }));
            const label = createSvg('text', {
                x, y: height - 24,
                class: 'market-line-axis-text', 'text-anchor': 'middle'
            });
            label.textContent = this.formatDate(date).slice(0, 5);
            svgFragment.append(label);
        });

        const legendFragment = document.createDocumentFragment();
        markets.forEach((market, marketIndex) => {
            const color = this.chartCommitteeColor(marketIndex);
            const validPoints = (market.points || []).filter(point => dateIndexes.has(point.date));
            if (!validPoints.length) return;

            const pointCoordinates = validPoints.map(point => ({
                ...point,
                x: xPosition(point.date),
                y: yPosition(point.averagePrice)
            }));
            const line = createSvg('polyline', {
                points: pointCoordinates.map(point => `${point.x},${point.y}`).join(' '),
                fill: 'none', stroke: color, 'stroke-width': 3,
                'stroke-linecap': 'round', 'stroke-linejoin': 'round',
                class: 'market-committee-line'
            });
            svgFragment.append(line);

            pointCoordinates.forEach(point => {
                const dot = createSvg('circle', {
                    cx: point.x, cy: point.y, r: 4.5,
                    fill: color, stroke: '#fff', 'stroke-width': 2,
                    class: 'market-price-dot', tabindex: 0, role: 'button',
                    'aria-label': `${market.market}, ${this.formatDate(point.date)}, ${this.formatPrice(point.averagePrice)}`
                });
                const title = createSvg('title');
                title.textContent = `${market.market} · ${this.formatDate(point.date)} · ${this.formatPrice(point.averagePrice)}`;
                dot.append(title);
                const showPointDetails = () => this.showChartPointDetails(
                    pointDetails,
                    market.market,
                    point,
                    data.unit,
                    color
                );
                dot.addEventListener('click', showPointDetails);
                dot.addEventListener('keydown', event => {
                    if (!['Enter', ' '].includes(event.key)) return;
                    event.preventDefault();
                    showPointDetails();
                });
                svgFragment.append(dot);
            });

            const legendItem = document.createElement('div');
            legendItem.className = 'market-chart-legend-item';
            const swatch = document.createElement('span');
            swatch.className = 'market-chart-legend-swatch';
            swatch.style.backgroundColor = color;
            const name = document.createElement('span');
            name.textContent = market.market;
            legendItem.append(swatch, name);
            legendFragment.append(legendItem);
        });

        svg.replaceChildren(svgFragment);
        legend.replaceChildren(legendFragment);
        const totalMarkets = Number(data.totalMarketCount || markets.length);
        limitNotice.hidden = Boolean(data.selectedMarket) || totalMarkets <= markets.length;
        limitNotice.textContent = window.AgriI18n.t('market.chartLimitNotice')
            .replace('{shown}', this.formatNumber(markets.length))
            .replace('{total}', this.formatNumber(totalMarkets));
        plot.hidden = false;
        status.hidden = true;
    },

    showChartPointDetails(container, market, point, unit, color) {
        const heading = document.createElement('strong');
        heading.textContent = market;
        const values = [
            [window.AgriI18n.t('market.date'), this.formatDate(point.date)],
            [window.AgriI18n.t('market.average'), this.formatPrice(point.averagePrice)],
            [window.AgriI18n.t('market.minimum'), this.formatPrice(point.minimumPrice)],
            [window.AgriI18n.t('market.maximum'), this.formatPrice(point.maximumPrice)],
            [window.AgriI18n.t('market.unit'), unit || '--']
        ];
        const grid = document.createElement('div');
        grid.className = 'market-chart-point-grid';
        values.forEach(([label, value]) => {
            const item = document.createElement('div');
            const labelElement = document.createElement('span');
            labelElement.textContent = label;
            const valueElement = document.createElement('b');
            valueElement.textContent = value;
            item.append(labelElement, valueElement);
            grid.append(item);
        });
        container.style.borderLeftColor = color;
        container.replaceChildren(heading, grid);
        container.hidden = false;
    },

    chartDates(startDate, endDate) {
        if (!startDate || !endDate) return [];
        const dates = [];
        const current = new Date(`${startDate}T00:00:00Z`);
        const end = new Date(`${endDate}T00:00:00Z`);
        while (current <= end && dates.length < 366) {
            dates.push(current.toISOString().slice(0, 10));
            current.setUTCDate(current.getUTCDate() + 1);
        }
        return dates;
    },

    chartCommitteeColor(index) {
        const hue = Math.round((index * 137.508) % 360);
        return `hsl(${hue} 68% 42%)`;
    },

    chartAxisMaximum(value) {
        if (!Number.isFinite(value) || value <= 0) return 100;
        const roughStep = value / 4;
        const magnitude = 10 ** Math.floor(Math.log10(roughStep));
        const normalized = roughStep / magnitude;
        const niceStep = normalized <= 1 ? 1 : normalized <= 2 ? 2 : normalized <= 5 ? 5 : 10;
        const step = niceStep * magnitude;
        return Math.ceil(value / step) * step;
    },

    formatCompactPrice(value) {
        const number = Number(value);
        if (!Number.isFinite(number)) return '--';
        return new Intl.NumberFormat(this.locale(), {
            style: 'currency', currency: 'INR', notation: 'compact', maximumFractionDigits: 1
        }).format(number);
    },

    locale() {
        return ({ en: 'en-IN', hi: 'hi-IN', mr: 'mr-IN' })[window.AgriI18n.current] || 'en-IN';
    },

    formatNumber(value) {
        if (value === null || value === undefined || value === '') return '--';
        const number = Number(value);
        return Number.isFinite(number) ? new Intl.NumberFormat(this.locale()).format(number) : '--';
    },

    formatPrice(value) {
        if (value === null || value === undefined || value === '') return '--';
        const number = Number(value);
        return Number.isFinite(number)
            ? new Intl.NumberFormat(this.locale(), { style: 'currency', currency: 'INR', maximumFractionDigits: 0 }).format(number)
            : '--';
    },

    formatDate(value) {
        if (!value) return '--';
        const [year, month, day] = value.split('-');
        return year && month && day ? `${day}/${month}/${year}` : value;
    }
};

window.MarketPriceController = MarketPriceController;
