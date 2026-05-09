/**
 * SQX Instrument Calculator — Axi Select
 * Atualizações ao minuto de taxas de câmbio e cálculos de Point Value
 */

// ── Estado ──
const state = {
    instruments: [],
    filtered: [],
    rates: {},
    lastUpdate: null,
    filter: 'all',
    search: '',
    autoRefresh: true,
    refreshInterval: null,
};

// ── Config ──
const RATES_API = 'https://api.exchangerate-api.com/v4/latest/USD';
const JSON_PATH = 'instruments.json';
const REFRESH_MS = 60000;

// ── Helpers ──
const $ = (sel) => document.querySelector(sel);
const $$ = (sel) => document.querySelectorAll(sel);

function formatTime(date) {
    return date.toLocaleTimeString('pt-PT', { hour: '2-digit', minute: '2-digit', second: '2-digit' });
}

function showToast(msg = 'Copiado!') {
    const toast = $('#toast');
    toast.querySelector('.toast-msg').textContent = msg;
    toast.classList.add('show');
    setTimeout(() => toast.classList.remove('show'), 2000);
}

async function copyText(text) {
    try {
        await navigator.clipboard.writeText(text);
        showToast(`Copiado: ${text}`);
    } catch {
        // fallback
        const ta = document.createElement('textarea');
        ta.value = text;
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        document.body.removeChild(ta);
        showToast(`Copiado: ${text}`);
    }
}

// ── Fetch Rates ──
async function fetchRates() {
    const badge = $('#rates-badge');
    const text = $('#rates-text');
    text.textContent = 'A actualizar...';
    badge.querySelector('.pulse').style.animation = 'none';

    try {
        const res = await fetch(RATES_API);
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const data = await res.json();
        state.rates = data.rates || {};
        state.rates['USD'] = 1.0;
        state.lastUpdate = new Date();

        text.textContent = 'Taxas actualizadas';
        $('#last-update').textContent = `Última actualização: ${formatTime(state.lastUpdate)}`;
        $('#rates-count').textContent = Object.keys(state.rates).length;
        badge.querySelector('.pulse').style.animation = '';

        renderCards();
        return true;
    } catch (err) {
        console.error('Rates fetch failed:', err);
        text.textContent = 'Taxas em cache';
        // Use fallback rates if available from JSON load
        return false;
    }
}

// ── Load Instruments ──
async function loadInstruments() {
    try {
        const res = await fetch(JSON_PATH);
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const data = await res.json();
        state.instruments = data.map(item => ({
            symbol: item.symbol,
            category: item.category,
            sqx: item.sqx_fields,
            meta: item.metadata,
        }));
        state.filtered = [...state.instruments];
        $('#total-instruments').textContent = state.instruments.length;
        return true;
    } catch (err) {
        console.error('JSON load failed:', err);
        $('#loading-overlay p').textContent = 'Erro ao carregar instrumentos. Verifica o ficheiro JSON.';
        return false;
    }
}

// ── Calculate Live Point Value ──
function calculateLivePointValue(inst) {
    const { category, sqx, meta } = inst;

    // Only forex and mini_fx need live recalculation
    if (category !== 'FOREX' && category !== 'MINI_FX') {
        return sqx['Point value in $'];
    }

    const contractSize = meta['Contract Size'] || '';
    const quoteCcy = meta['Quote Currency'] || 'USD';

    // Parse contract size number
    const sizeMatch = contractSize.replace(/,/g, '').match(/(\d+)/);
    if (!sizeMatch) return sqx['Point value in $'];

    const size = parseInt(sizeMatch[1], 10);
    const rate = state.rates[quoteCcy] || 1.0;

    // Point Value = Contract Size × Rate(Quote → USD)
    const pv = Math.round(size * rate);
    return pv.toString();
}

function getLiveFields(inst) {
    const base = { ...inst.sqx };
    const livePV = calculateLivePointValue(inst);
    base['Point value in $'] = livePV;
    return base;
}

// ── Render ──
function renderCards() {
    const grid = $('#cards-grid');
    const empty = $('#empty-state');

    // Filter
    state.filtered = state.instruments.filter(inst => {
        const matchCat = state.filter === 'all' || inst.category === state.filter;
        const q = state.search.toUpperCase();
        const matchSearch = !q || inst.symbol.toUpperCase().includes(q) || inst.sqx.Description.toUpperCase().includes(q);
        return matchCat && matchSearch;
    });

    $('#visible-instruments').textContent = state.filtered.length;

    if (state.filtered.length === 0) {
        grid.innerHTML = '';
        empty.style.display = 'block';
        return;
    }
    empty.style.display = 'none';

    grid.innerHTML = state.filtered.map(inst => createCard(inst)).join('');

    // Attach copy handlers
    $$('.form-value').forEach(el => {
        el.addEventListener('click', () => copyText(el.dataset.value));
    });
}

function createCard(inst) {
    const sqx = getLiveFields(inst);
    const isLive = inst.category === 'FOREX' || inst.category === 'MINI_FX';
    const pvIndicator = isLive ? '<span class="live-dot"></span>' : '';

    const metaRows = [
        ['Contract Size', inst.meta['Contract Size'] || '—'],
        ['Leverage', inst.meta['Leverage/Margin'] || '—'],
        ['Value per Pip', inst.meta['Value per Pip'] || '—'],
    ];

    if (isLive && inst.meta['Quote Currency']) {
        const rate = state.rates[inst.meta['Quote Currency']] || 1.0;
        metaRows.push(['Rate to USD', rate.toFixed(6)]);
        metaRows.push(['Quote Currency', inst.meta['Quote Currency']]);
    }

    const metaHtml = metaRows.map(([k, v]) => `
        <div class="meta-row"><span class="meta-key">${k}:</span><span class="meta-val">${v}</span></div>
    `).join('');

    const field = (label, key) => {
        const val = sqx[key] || '';
        return `
        <div class="form-field">
            <span class="form-label">${label}</span>
            <div class="form-value" data-value="${val}" title="Clique para copiar">
                <span class="val">${val}</span>
                <span class="copy-hint">copiar</span>
            </div>
        </div>`;
    };

    // Left column fields (same order as SQX form)
    const leftCol = [
        field('Broker profile', 'Broker profile'),
        field('Data type', 'Data type'),
        field('Pip/Tick size *', 'Pip/Tick size'),
        field('Default spread * pips', 'Default spread * pips'),
        field('Order size multiplier', 'Order size multiplier'),
    ].join('');

    // Right column fields (same order as SQX form)
    const rightCol = [
        field('Instrument *', 'Instrument'),
        field('Description', 'Description'),
        field('Point value in $ *', 'Point value in $'),
        field('Pip/Tick step *', 'Pip/Tick step'),
        field('Default slippage * pips', 'Default slippage * pips'),
        field('Min distance', 'Min distance'),
        field('Order size step', 'Order size step'),
    ].join('');

    return `
    <article class="card" data-symbol="${inst.symbol}" data-category="${inst.category}">
        <div class="card-header">
            <div class="card-symbol">
                <span class="sym-badge">${inst.symbol}</span>
                <span class="sym-cat">${inst.category.replace('_', ' ')}</span>
            </div>
            <div class="card-actions">
                <button class="icon-btn" title="Copiar todos os campos" onclick="copyAllFields('${inst.symbol}')">📋</button>
            </div>
        </div>
        <div class="card-body">
            <div class="form-grid form-grid--two-cols">
                <div class="form-col">
                    ${leftCol}
                </div>
                <div class="form-col">
                    ${rightCol}
                </div>
            </div>

            <div class="card-section">
                <div class="card-section-title">Default commissions model</div>
                <div class="commission-options">
                    <span class="comm-opt active">None</span>
                    <span class="comm-opt">Per trade</span>
                    <span class="comm-opt">Percentage based</span>
                    <span class="comm-opt">Size based</span>
                    <span class="comm-opt">Stockpicker</span>
                </div>
            </div>

            <div class="card-section">
                <div class="card-section-title">Swap</div>
                <div class="swap-grid">
                    <div class="form-field full-width">
                        <span class="form-label">Swap Use</span>
                        <div class="form-value" data-value="true"><span class="val">true (ON)</span><span class="copy-hint">copiar</span></div>
                    </div>
                    ${field('Swap type', 'Swap type')}
                    ${field('Long ($/day)', 'Swap Long ($/day)')}
                    ${field('Short ($/day)', 'Swap Short ($/day)')}
                    ${field('Triple swap on', 'Triple swap on')}
                    ${field('Rollout hour', 'Rollout hour')}
                </div>
            </div>

            <div class="card-meta">
                ${metaHtml}
            </div>
        </div>
    </article>`;
}

// ── Copy All Fields ──
window.copyAllFields = function(symbol) {
    const inst = state.instruments.find(i => i.symbol === symbol);
    if (!inst) return;
    const sqx = getLiveFields(inst);
    const lines = [
        `=== ${symbol} — ${sqx.Description} ===`,
        `Broker profile:        ${sqx['Broker profile']}`,
        `Data type:             ${sqx['Data type']}`,
        `Instrument:            ${sqx['Instrument']}`,
        `Description:           ${sqx['Description']}`,
        `Pip/Tick size:         ${sqx['Pip/Tick size']}`,
        `Pip/Tick step:         ${sqx['Pip/Tick step']}`,
        `Point value in $:      ${sqx['Point value in $']}`,
        `Default spread:        ${sqx['Default spread * pips']}`,
        `Default slippage:      ${sqx['Default slippage * pips']}`,
        `Min distance:          ${sqx['Min distance']}`,
        `Order size multiplier: ${sqx['Order size multiplier']}`,
        `Order size step:       ${sqx['Order size step']}`,
        `Commissions:           ${sqx['Default commissions model']}`,
        `Swap Use:              ${sqx['Swap Use']}`,
        `Swap type:             ${sqx['Swap type']}`,
        `Swap Long:             ${sqx['Swap Long ($/day)']}`,
        `Swap Short:            ${sqx['Swap Short ($/day)']}`,
        `Triple swap on:        ${sqx['Triple swap on']}`,
        `Rollout hour:          ${sqx['Rollout hour']}`,
    ];
    copyText(lines.join('\n'));
};

// ── Event Listeners ──
function setupEvents() {
    // Search
    const searchInput = $('#search-input');
    const clearBtn = $('#clear-btn');

    searchInput.addEventListener('input', (e) => {
        state.search = e.target.value.trim();
        clearBtn.style.display = state.search ? 'block' : 'none';
        renderCards();
    });

    clearBtn.addEventListener('click', () => {
        searchInput.value = '';
        state.search = '';
        clearBtn.style.display = 'none';
        renderCards();
    });

    // Filters
    $$('.filter-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            $$('.filter-btn').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            state.filter = btn.dataset.filter;
            renderCards();
        });
    });

    // Auto refresh toggle
    $('#auto-refresh').addEventListener('change', (e) => {
        state.autoRefresh = e.target.checked;
        if (state.autoRefresh) {
            startAutoRefresh();
        } else {
            stopAutoRefresh();
        }
    });

    // Dark mode toggle
    $('#dark-mode').addEventListener('change', (e) => {
        // Simple dark mode is default; this could toggle a light class
        document.body.classList.toggle('light-mode', !e.target.checked);
    });
}

function startAutoRefresh() {
    if (state.refreshInterval) clearInterval(state.refreshInterval);
    state.refreshInterval = setInterval(() => {
        if (state.autoRefresh) fetchRates();
    }, REFRESH_MS);
}

function stopAutoRefresh() {
    if (state.refreshInterval) {
        clearInterval(state.refreshInterval);
        state.refreshInterval = null;
    }
}

// ── Init ──
async function init() {
    setupEvents();

    // Load data in parallel
    const [instrumentsOk, ratesOk] = await Promise.all([
        loadInstruments(),
        fetchRates(),
    ]);

    if (instrumentsOk) {
        $('#loading-overlay').classList.add('hidden');
        renderCards();
    }

    if (state.autoRefresh) {
        startAutoRefresh();
    }
}

// Start
document.addEventListener('DOMContentLoaded', init);
