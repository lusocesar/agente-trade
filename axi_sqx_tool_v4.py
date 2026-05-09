#!/usr/bin/env python3
"""
axi_sqx_tool_v4.py

Ferramenta profissional v4 para extrair especificações da Axi Select e mapear
para o StrategyQuant X — com output otimizado para preenchimento campo a campo
do formulário "Add Instrument".

MODO QUOTE (default/recomendado — documentação oficial SQ):
    Point Value = Contract Size × Taxa(Quote Currency → USD)
    Fonte: https://strategyquant.com/forum/topic/3214-how-to-dont-forget-the-point-value/

MODO BASE (interpretação alternativa):
    Point Value = Contract Size × Taxa(Base Currency → USD)

USO:
    python3 axi_sqx_tool_v4.py EURUSD              # modo quote (default)
    python3 axi_sqx_tool_v4.py EURAUD --mode base  # modo base
    python3 axi_sqx_tool_v4.py EURAUD --verify     # validar cálculo
    python3 axi_sqx_tool_v4.py --docs              # ver documentação
    python3 axi_sqx_tool_v4.py --form EURUSD       # formato formulário SQX
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import fitz

# ---------------------------------------------------------------------------
# CONSTANTES
# ---------------------------------------------------------------------------

PDF_PATH = Path(__file__).parent / "product-schedule.pdf"
RATES_PATH = Path(__file__).parent / "exchange_rates.json"
CSV_PATH = Path(__file__).parent / "axi_select_sqx_instruments.csv"
JSON_PATH = Path(__file__).parent / "axi_select_sqx_instruments.json"
PRESET_PATH = Path(__file__).parent / "axi_select_sqx_preset.txt"

DEFAULT_RATES: Dict[str, float] = {
    "USD": 1.0000, "EUR": 1.1200, "GBP": 1.3000, "AUD": 0.6500,
    "NZD": 0.6000, "CAD": 0.7300, "CHF": 1.1800, "JPY": 0.0067,
    "NOK": 0.0900, "SEK": 0.0950, "SGD": 0.7500, "PLN": 0.2500,
    "ZAR": 0.0550, "MXN": 0.0490, "CZK": 0.0430, "HUF": 0.0027,
    "CNH": 0.1380, "ILS": 0.2800, "INR": 0.0120, "THB": 0.0290,
    "TWD": 0.0310, "IDR": 0.000062, "KRW": 0.00072, "AED": 0.2720,
    "HKD": 0.1280, "RUB": 0.0110, "TRY": 0.0310, "DKK": 0.1450,
}


# ---------------------------------------------------------------------------
# MODELOS
# ---------------------------------------------------------------------------

@dataclass
class Instrument:
    symbol: str
    description: str
    category: str
    leverage: str
    contract_size: str
    contract_currency: str
    value_per_pip: str
    min_tick_increment: str
    min_trade_size: str
    max_trade_size: str
    financing_day: str
    open_monday: str
    close_friday: str
    trading_break: str
    time_zone: str
    margin_rate: Optional[str] = None
    exchange_ticker: Optional[str] = None
    trade_step_size: Optional[str] = None

    def quote_currency(self) -> str:
        m = re.match(r"^([A-Z]{3})\s", self.value_per_pip)
        return m.group(1) if m else "USD"

    def base_currency(self) -> str:
        """Extrai a moeda base do contract size."""
        m = re.match(r"^([A-Z]{3})\s", self.contract_size)
        return m.group(1) if m else "USD"


# ---------------------------------------------------------------------------
# TAXAS
# ---------------------------------------------------------------------------

def load_rates() -> Dict[str, float]:
    if RATES_PATH.exists():
        try:
            with open(RATES_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
                rates = data.get("rates", {})
                if rates:
                    return {k: float(v) for k, v in rates.items()}
        except Exception:
            pass
    return dict(DEFAULT_RATES)


def save_rates(rates: Dict[str, float]) -> None:
    with open(RATES_PATH, "w", encoding="utf-8") as f:
        json.dump({"updated": datetime.now().isoformat(), "rates": rates}, f, indent=2, ensure_ascii=False)


def update_rates_from_api() -> Dict[str, float]:
    import urllib.request
    url = "https://api.exchangerate-api.com/v4/latest/USD"
    try:
        with urllib.request.urlopen(url, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            rates = {"USD": 1.0}
            for ccy, rate in data.get("rates", {}).items():
                rates[ccy] = float(rate)
            save_rates(rates)
            print(f"[OK] Taxas actualizadas em {data.get('date', 'hoje')}")
            return rates
    except Exception as e:
        print(f"[AVISO] API falhou: {e}")
        return load_rates()


RATES = load_rates()


def get_rate(ccy: str) -> float:
    return RATES.get(ccy.upper(), 1.0)


# ---------------------------------------------------------------------------
# PARSER PDF
# ---------------------------------------------------------------------------

def extract_text_from_pdf(pdf_path: Path) -> str:
    doc = fitz.open(str(pdf_path))
    lines: List[str] = []
    for i in range(len(doc)):
        for block in doc.load_page(i).get_text("blocks"):
            text = block[4] if isinstance(block[4], str) else str(block[4])
            text = " ".join(text.split())
            if text:
                lines.append(text)
    return "\n".join(lines)


def _forex_syms() -> str:
    return "|".join([
        "AUDCAD","AUDCHF","AUDJPY","AUDNOK","AUDNZD","AUDSGD","AUDUSD",
        "CADCHF","CADJPY","CADSGD","CHFJPY","CHFSEK","CHFSGD",
        "EURAUD","EURCAD","EURCHF","EURGBP","EURJPY","EURNOK","EURNZD",
        "EURPLN","EURSEK","EURSGD","EURUSD","EURZAR",
        "GBPAUD","GBPCAD","GBPCHF","GBPJPY","GBPMXN","GBPNOK","GBPNZD",
        "GBPPLN","GBPSEK","GBPSGD","GBPUSD","GBPZAR","NOKJPY",
        "NZDCAD","NZDCHF","NZDJPY","NZDUSD","SGDJPY",
        "USDCAD","USDCHF","USDCNH","USDCZK","USDHUF","USDIDR","USDILS",
        "USDINR","USDJPY","USDKRW","USDMXN","USDNOK","USDPLN","USDSEK",
        "USDSGD","USDTHB","USDTWD","USDZAR","ZARJPY",
    ])


def parse_forex(text: str) -> List[Instrument]:
    instruments: List[Instrument] = []
    pattern = re.compile(
        rf"^({_forex_syms()})\s+"
        r"(.+?)\s+(\d+:\d+)\s+"
        r"([A-Z]{3}\s+[\d,]+)\s+"
        r"([A-Z]{3}\s+[\d,]+\s+per\s+[\d.]+)\s+"
        r"(\d\.\d+)\s+(\d+)\s+"
        r"(Wednesday|Thursday|Friday)\s+"
        r"([\d:]+)\s+([\d:]+)\s+"
        r"([\d:–\s–\.\-]+)\s+"
        r"(MT4\s*server|New\s*York|GMT|Singapore/\s*New\s*York)$",
        re.MULTILINE,
    )
    for m in pattern.finditer(text):
        sym, desc, lev, csize, vpip, minlot, maxlot, fin, opn, clo, brk, tz = m.groups()
        tick = "0.001" if "JPY" in sym else "0.00001"
        cc = csize.split()[0]
        instruments.append(Instrument(
            sym, desc.strip(), "FOREX", lev, csize, cc, vpip, tick,
            minlot, maxlot, fin, opn, clo, brk.strip(), tz,
        ))
    return instruments


def parse_mini_fx(text: str) -> List[Instrument]:
    instruments: List[Instrument] = []
    pattern = re.compile(
        r"^(EURUSD\.min|GBPUSD\.min|USDJPY\.min|EURJPY\.min|GBPJPY\.min|XAUUSD\.min)\s+"
        r"(.+?)\s+(\d+:\d+)\s+"
        r"([\d,]+\s+(?:EUR|GBP|USD|JPY|ounces))\s+"
        r"([A-Z]{3}\s+[\d.]+\s+per\s+[\d.]+)\s+"
        r"([\d.]+)\s+(\d+)\s+"
        r"(Wednesday|Thursday|Friday)\s+"
        r"([\d:]+)\s+([\d:]+)\s+"
        r"([\d:–\s–\.\-]+)\s+(MT4\s*server)$",
        re.MULTILINE,
    )
    for m in pattern.finditer(text):
        sym, desc, lev, csize, vpip, minlot, maxlot, fin, opn, clo, brk, tz = m.groups()
        tick = "0.001" if "JPY" in sym else ("0.01" if "XAU" in sym else "0.00001")
        cc = vpip.split()[0]
        instruments.append(Instrument(
            sym, desc.strip(), "MINI_FX", lev, csize, cc, vpip, tick,
            minlot, maxlot, fin, opn, clo, brk.strip(), tz,
        ))
    return instruments


def parse_bullion(text: str) -> List[Instrument]:
    instruments: List[Instrument] = []
    pattern = re.compile(
        r"^(XAGUSD|XAUAUD|XAUCHF|XAUEUR|XAUGBP|XAUUSD|XPTUSD)\s+"
        r"(.+?)\s+(\d+:\d+)\s+([\d,]+)\s+"
        r"([A-Z]{3}\s+[\d.]+\s+per\s+[\d.]+)\s+"
        r"(\d\.\d+)\s+(\d+)\s+"
        r"(Wednesday|Thursday|Friday)\s+"
        r"([\d:]+)\s+([\d:]+)\s+"
        r"([\d:–\s–\.\-]+)\s+(MT4\s*server)$",
        re.MULTILINE,
    )
    for m in pattern.finditer(text):
        sym, desc, lev, csize, vpip, minlot, maxlot, fin, opn, clo, brk, tz = m.groups()
        cc = vpip.split()[0]
        instruments.append(Instrument(
            sym, desc.strip(), "BULLION", lev, csize, cc, vpip, "0.01",
            minlot, maxlot, fin, opn, clo, brk.strip(), tz,
        ))
    return instruments


def parse_crypto(text: str) -> List[Instrument]:
    instruments: List[Instrument] = []
    pattern = re.compile(
        r"^([A-Z]+-[A-Z]+|[A-Z]+USD|[A-Z]+JPY)\s+"
        r"(.+?)\s+([\d.]+%)\s+"
        r"([\d,]+\s*(?:tokens?|coins?|token|coin))\s+"
        r"(USD\s+[\d.]+\s+per\s+[\$\d.]+|JPY\s+[\d.]+\s+per\s+\d+)\s+"
        r"(\d+\.?\d*)\s+(\d+)\s+(Friday)\s+"
        r"([\d:]+)\s+([\d:]+)\s+(.+?)$",
        re.MULTILINE,
    )
    for m in pattern.finditer(text):
        sym, desc, margin, csize, vpip, minlot, maxlot, fin, opn, clo, brk = m.groups()
        cc = vpip.split()[0]
        instruments.append(Instrument(
            sym, desc.strip(), "CRYPTO", "", csize, cc, vpip, "0.01",
            minlot, maxlot, fin, opn, clo, brk.strip(), "MT4 server",
            margin_rate=margin,
        ))
    return instruments


def parse_commodity_cash(text: str) -> List[Instrument]:
    instruments: List[Instrument] = []
    pattern = re.compile(
        r"^(USOIL|UKOIL)\s+(.+?)\s+([\d.]+%)\s+"
        r"(USD\s+\d+\s+Barrels)\s+"
        r"(USD\s+[\d.]+\s+per\s+[\$\d.]+)\s+"
        r"(\d+)\s+(\d+)\s+(Friday)\s+"
        r"([\d:]+\s+Sunday)\s+([\d:]+\s+Friday)\s+"
        r"([\d:–\s–\.\-]+)\s+(New\s*York|London)$",
        re.MULTILINE,
    )
    for m in pattern.finditer(text):
        sym, desc, margin, csize, vpip, minlot, maxlot, fin, opn, clo, brk, tz = m.groups()
        instruments.append(Instrument(
            sym, desc.strip(), "COMMODITY_CASH", "", csize, "USD", vpip, "0.01",
            minlot, maxlot, fin, opn, clo, brk.strip(), tz, margin_rate=margin,
        ))
    return instruments


def parse_commodity_futures(text: str) -> List[Instrument]:
    instruments: List[Instrument] = []
    pattern = re.compile(
        r"^(BRENT\.fs|COCOA\.fs|COFFEE\.fs|COPPER\.fs|NATGAS\.fs|SOYBEAN\.fs|WTI\.fs)\s+"
        r"(.+?)\s+([\d.]+%)\s+"
        r"([\d,]+\s*(?:barrels|metric\s+tonnes|lbs|MMBtu|bushels))\s+"
        r"(USD\s+[\d.]+\s+per\s+[\d.]+)\s+"
        r"(\d\.\d+)\s+(\d+)\s+"
        r"([\d:]+\s+Sunday)\s+([\d:]+\s+Friday)\s+"
        r"([\d:–\s–\.\-]+)\s+(New\s*York|Chicago|London)$",
        re.MULTILINE,
    )
    for m in pattern.finditer(text):
        sym, desc, margin, csize, vpip, minlot, maxlot, opn, clo, brk, tz = m.groups()
        instruments.append(Instrument(
            sym, desc.strip(), "COMMODITY_FUTURES", "", csize, "USD", vpip, "0.01",
            minlot, maxlot, "", opn, clo, brk.strip(), tz, margin_rate=margin,
        ))
    return instruments


def parse_index_cash(text: str) -> List[Instrument]:
    instruments: List[Instrument] = []
    pattern = re.compile(
        r"^(AUS200|CN50|EU50|FRA40|GER40|HK50|IT40|JPN225|NETH25|SGFREE|SPA35|SWI20|UK100|US30|US500|USTECH|USTEC|NAS100|SPX500)\s+"
        r"(.+?)\s+([\d.]+%)\s+"
        r"([A-Z]{3}\s+\d+\s*x?\s*[A-Za-z]*)\s+"
        r"([A-Z]{3}\s+[\d.]+\s+per\s+[\d.]+)\s+"
        r"(\d+)\s+(\d+)\s+(.+?)\s+"
        r"([\d:]+\s+(?:Monday|SGT|Sunday))\s+"
        r"([\d:]+\s+(?:Friday|CET|Saturday|Sunday))\s+"
        r"([\d:–\s–\.\-]+)\s+([A-Za-z/\s]+)$",
        re.MULTILINE,
    )
    for m in pattern.finditer(text):
        sym, desc, margin, csize, vpip, minlot, maxlot, frr, opn, clo, brk, tz = m.groups()
        cc = vpip.split()[0]
        tick = "0.01" if "SGFREE" in sym else "1.00"
        instruments.append(Instrument(
            sym, desc.strip(), "INDEX_CASH", "", csize, cc, vpip, tick,
            minlot, maxlot, "", opn, clo, brk.strip(), tz.strip(), margin_rate=margin,
        ))
    return instruments


def parse_index_futures(text: str) -> List[Instrument]:
    instruments: List[Instrument] = []
    pattern = re.compile(
        r"^(CAC40\.fs|CHINA50\.fs|DAX40\.fs|DJ30\.fs|EUSTX50\.fs|FT100\.fs|HSI\.fs|NK225\.fs|NAS100\.fs|S&P\.fs|SPI200\.fs)\s+"
        r"(.+?)\s+([\d.]+%)\s+"
        r"([A-Z]{3}\s+\d+\s*x\s*[A-Za-z]*)\s+"
        r"([A-Z]{3}\s+[\d.]+\s+per\s+[\d.]+)\s+"
        r"(\d\.\d+)\s+(\d+)\s+"
        r"([\d:]+\s+(?:Sunday|SGT|Monday))\s+"
        r"([\d:]+\s+(?:Friday|CET|Saturday))\s+"
        r"([\d:–\s–\.\-]+)\s+([A-Za-z\s&]+)$",
        re.MULTILINE,
    )
    for m in pattern.finditer(text):
        sym, desc, margin, csize, vpip, minlot, maxlot, opn, clo, brk, tz = m.groups()
        cc = vpip.split()[0]
        instruments.append(Instrument(
            sym, desc.strip(), "INDEX_FUTURES", "", csize, cc, vpip, "0.01",
            minlot, maxlot, "", opn, clo, brk.strip(), tz.strip(), margin_rate=margin,
        ))
    return instruments


HARDCODED: List[Instrument] = [
    Instrument("US30", "US 30", "INDEX_CASH", "", "USD 1 x Index", "USD", "USD 1 per 1.00", "1.00", "1", "250", "", "18:00 Sunday", "16:59 Friday", "16:59 – 18:00", "New York", margin_rate="0.5%"),
    Instrument("US500", "S&P 500", "INDEX_CASH", "", "USD 1 x Index", "USD", "USD 1 per 1.00", "1.00", "1", "250", "", "18:00 Sunday", "16:59 Friday", "16:59 – 18:00", "New York", margin_rate="0.5%"),
    Instrument("GER40", "Germany 40", "INDEX_CASH", "", "EUR 1 x Index", "EUR", "EUR 1 per 1.00", "1.00", "1", "250", "", "18:00 Sunday", "16:59 Friday", "16:59 – 18:00", "New York", margin_rate="0.5%"),
    Instrument("UK100", "UK 100", "INDEX_CASH", "", "GBP 1 x Index", "GBP", "GBP 1 per 1.00", "1.00", "1", "250", "", "18:00 Sunday", "16:59 Friday", "16:59 – 18:00", "New York", margin_rate="0.5%"),
    Instrument("AUS200", "Australia 200", "INDEX_CASH", "", "AUD 1 x Index", "AUD", "AUD 1 per 1.00", "1.00", "1", "250", "", "09:50 Monday", "06:59 Saturday", "06:59 – 09:50", "Sydney", margin_rate="0.5%"),
    Instrument("JPN225", "Japan 225", "INDEX_CASH", "", "JPY 100 x Index", "JPY", "JPY 100 per 1.00", "1.00", "1", "100", "", "18:00 Sunday", "16:59 Friday", "16:59 – 18:00", "New York", margin_rate="0.5%"),
]


def parse_all() -> List[Instrument]:
    text = extract_text_from_pdf(PDF_PATH)
    all_insts: List[Instrument] = []
    all_insts.extend(parse_mini_fx(text))
    all_insts.extend(parse_forex(text))
    all_insts.extend(parse_bullion(text))
    all_insts.extend(parse_crypto(text))
    all_insts.extend(parse_commodity_cash(text))
    all_insts.extend(parse_commodity_futures(text))
    all_insts.extend(parse_index_cash(text))
    all_insts.extend(parse_index_futures(text))
    parsed = {i.symbol: i for i in all_insts}
    for inst in HARDCODED:
        parsed[inst.symbol] = inst
    return list(parsed.values())


# ---------------------------------------------------------------------------
# CÁLCULO DO POINT VALUE — MODO QUOTE (default) E MODO BASE
# ---------------------------------------------------------------------------

def calculate_point_value(inst: Instrument, mode: str = "quote") -> str:
    """
    mode='quote': Documentação oficial SQ — converte moeda de COTAÇÃO para USD
    mode='base':  Interpretação alternativa — converte moeda BASE para USD
    """
    if inst.category in ("FOREX", "MINI_FX"):
        contract_units = 10000 if ".min" in inst.symbol else 100000
        if mode == "base":
            ccy = inst.base_currency()
        else:
            ccy = inst.quote_currency()
        rate = get_rate(ccy)
        return str(int(contract_units * rate))

    if inst.category == "BULLION":
        return "5000" if "XAG" in inst.symbol else "100"

    if inst.category in ("INDEX_CASH", "INDEX_FUTURES"):
        m = re.search(r"([\d.]+)\s*x\s*[A-Za-z]", inst.contract_size)
        if m:
            return m.group(1)
        m2 = re.search(r"([\d.]+)\s+per", inst.value_per_pip)
        if m2:
            return m2.group(1)
        return "1"

    if inst.category == "COMMODITY_CASH":
        return "10"

    if inst.category == "COMMODITY_FUTURES":
        m = re.search(r"([\d,]+)", inst.contract_size)
        if m:
            return m.group(1).replace(",", "")
        m2 = re.search(r"USD\s+([\d.]+)\s+per", inst.value_per_pip)
        if m2:
            return m2.group(1)
        return "1"

    if inst.category == "CRYPTO":
        m = re.search(r"USD\s+([\d.]+)\s+per", inst.value_per_pip)
        if m:
            return m.group(1)
        return "1"

    return "1"


def calculate_pip_data(inst: Instrument) -> Tuple[str, str]:
    if inst.category in ("FOREX", "MINI_FX"):
        if "JPY" in inst.symbol:
            return ("0.01", "0.001")
        return ("0.0001", "0.00001")
    if inst.category == "BULLION":
        return ("0.1", "0.01") if "XAG" in inst.symbol else ("1.00", "0.01")
    if inst.category in ("INDEX_CASH", "INDEX_FUTURES"):
        return ("0.10", "0.01") if "SGFREE" in inst.symbol else ("1.00", "1.00")
    if inst.category == "COMMODITY_CASH":
        return ("0.01", "0.01")
    if inst.category == "COMMODITY_FUTURES":
        return ("0.10", "0.01")
    if inst.category == "CRYPTO":
        return ("1.00", "0.01")
    return ("0.01", "0.01")


def calculate_spread(inst: Instrument) -> str:
    if inst.category in ("FOREX", "MINI_FX"):
        if inst.symbol in ("EURUSD", "GBPUSD", "USDJPY"):
            return "1.0"
        if inst.symbol in ("AUDUSD", "USDCAD", "EURGBP", "USDCHF"):
            return "1.5"
        if "JPY" in inst.symbol:
            return "2.0"
        return "3.0"
    if inst.category == "BULLION":
        return "3" if "XAG" in inst.symbol else "35"
    if inst.category == "CRYPTO":
        return "50"
    if inst.category in ("INDEX_CASH", "INDEX_FUTURES"):
        return "1.0"
    if inst.category in ("COMMODITY_CASH", "COMMODITY_FUTURES"):
        return "5"
    return "1"


def verify_calculation(inst: Instrument) -> dict:
    """Compara ambos os métodos e mostra qual está mais próximo do valor real."""
    pv_quote = int(calculate_point_value(inst, "quote"))
    pv_base = int(calculate_point_value(inst, "base"))
    pip_size = float(calculate_pip_data(inst)[0])
    pip_value_quote = pv_quote * pip_size
    pip_value_base = pv_base * pip_size

    # Valor real do pip na moeda de cotação (do PDF)
    m = re.search(r"per\s+([\d.]+)", inst.value_per_pip)
    real_pip_size = float(m.group(1)) if m else pip_size
    m2 = re.search(r"([\d.]+)\s+per", inst.value_per_pip)
    real_pip_value_in_quote = float(m2.group(1)) if m2 else 10.0

    # Taxa para converter para USD
    rate = get_rate(inst.quote_currency())
    real_pip_usd = real_pip_value_in_quote * rate

    return {
        "symbol": inst.symbol,
        "quote_ccy": inst.quote_currency(),
        "base_ccy": inst.base_currency(),
        "rate": rate,
        "pv_quote": pv_quote,
        "pv_base": pv_base,
        "pip_value_quote_usd": pip_value_quote,
        "pip_value_base_usd": pip_value_base,
        "pip_value_real_usd": real_pip_usd,
        "winner": "quote" if abs(pip_value_quote - real_pip_usd) < abs(pip_value_base - real_pip_usd) else "base",
    }


# ---------------------------------------------------------------------------
# MAPEAMENTO SQX — INCLUI TODOS OS CAMPOS DO FORMULÁRIO "ADD INSTRUMENT"
# ---------------------------------------------------------------------------

def get_sqx_fields(inst: Instrument, mode: str = "quote") -> dict:
    data_type_map = {
        "FOREX": "Forex", "MINI_FX": "Forex", "BULLION": "CFD",
        "CRYPTO": "CFD", "COMMODITY_CASH": "CFD", "COMMODITY_FUTURES": "Futures",
        "INDEX_CASH": "CFD", "INDEX_FUTURES": "Futures",
    }
    data_type = data_type_map.get(inst.category, "Forex")
    pip_size, pip_step = calculate_pip_data(inst)
    point_value = calculate_point_value(inst, mode)
    spread = calculate_spread(inst)
    slippage = "1" if inst.category in ("FOREX", "MINI_FX") else "2"
    order_mult = inst.min_trade_size if inst.min_trade_size else "1"
    order_step = inst.trade_step_size if inst.trade_step_size else inst.min_trade_size
    if not order_step:
        order_step = "0.01" if inst.category in ("FOREX", "MINI_FX", "BULLION") else "1"

    # Campos na ORDEM EXATA do formulário SQX (esquerda→direita, topo→baixo)
    return {
        # ── Coluna Esquerda ──
        "Broker profile": "Axi Select",
        "Data type": data_type,
        "Pip/Tick size": pip_size,
        "Default spread * pips": spread,
        "Order size multiplier": order_mult,
        # ── Coluna Direita ──
        "Instrument": inst.symbol,
        "Description": inst.description,
        "Point value in $": point_value,
        "Pip/Tick step": pip_step,
        "Default slippage * pips": slippage,
        "Min distance": "0",
        "Order size step": order_step,
        # ── Commissions ──
        "Default commissions model": "None",
        # ── Swap ──
        "Swap Use": "true",
        "Swap type": "money",
        "Swap Long ($/day)": "0",
        "Swap Short ($/day)": "0",
        "Triple swap on": inst.financing_day or "WEDNESDAY",
        "Rollout hour": "23:00",
        # ── Metadados (não aparecem no formulário) ──
        "_Contract Size": inst.contract_size,
        "_Leverage/Margin": inst.leverage or inst.margin_rate or "N/A",
        "_Value per Pip": inst.value_per_pip,
        "_Quote Currency": inst.quote_currency() if inst.category in ("FOREX", "MINI_FX") else "N/A",
        "_Base Currency": inst.base_currency() if inst.category in ("FOREX", "MINI_FX") else "N/A",
        "_Rate to USD": f"{get_rate(inst.quote_currency() if mode == 'quote' else inst.base_currency()):.6f}" if inst.category in ("FOREX", "MINI_FX") else "N/A",
        "_Max Trade Size": inst.max_trade_size,
        "_Trading Break": inst.trading_break,
        "_Time Zone": inst.time_zone,
    }


# ---------------------------------------------------------------------------
# EXPORTAÇÃO
# ---------------------------------------------------------------------------

def export_csv(instruments: List[Instrument], path: Path, mode: str = "quote") -> None:
    fieldnames = [
        "symbol", "description", "category", "data_type",
        "pip_tick_size", "pip_tick_step", "point_value",
        "default_spread", "default_slippage", "min_distance",
        "order_size_multiplier", "order_size_step", "commissions_model",
        "triple_swap", "rollout_hour", "contract_size", "leverage",
        "value_per_pip", "quote_currency", "base_currency", "rate_to_usd",
        "max_trade_size", "time_zone",
    ]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for inst in sorted(instruments, key=lambda x: x.symbol):
            sqx = get_sqx_fields(inst, mode)
            writer.writerow({
                "symbol": inst.symbol,
                "description": inst.description,
                "category": inst.category,
                "data_type": sqx["Data type"],
                "pip_tick_size": sqx["Pip/Tick size"],
                "pip_tick_step": sqx["Pip/Tick step"],
                "point_value": sqx["Point value in $"],
                "default_spread": sqx["Default spread * pips"],
                "default_slippage": sqx["Default slippage * pips"],
                "min_distance": sqx["Min distance"],
                "order_size_multiplier": sqx["Order size multiplier"],
                "order_size_step": sqx["Order size step"],
                "commissions_model": sqx["Default commissions model"],
                "triple_swap": sqx["Triple swap on"],
                "rollout_hour": sqx["Rollout hour"],
                "contract_size": sqx["_Contract Size"],
                "leverage": sqx["_Leverage/Margin"],
                "value_per_pip": sqx["_Value per Pip"],
                "quote_currency": sqx["_Quote Currency"],
                "base_currency": sqx["_Base Currency"],
                "rate_to_usd": sqx["_Rate to USD"],
                "max_trade_size": sqx["_Max Trade Size"],
                "time_zone": sqx["_Time Zone"],
            })


def export_preset(instruments: List[Instrument], path: Path, symbols: List[str], mode: str = "quote") -> None:
    with open(path, "w", encoding="utf-8") as f:
        for sym in symbols:
            matches = [i for i in instruments if i.symbol.upper() == sym.upper()]
            if not matches:
                f.write(f"\n{'='*60}\n[SÍMBOLO NÃO ENCONTRADO: {sym}]\n")
                continue
            for inst in matches:
                sqx = get_sqx_fields(inst, mode)
                f.write(f"\n{'='*60}\n")
                f.write(f"  {inst.symbol} — {inst.description}\n")
                f.write(f"{'='*60}\n")
                for key, val in sqx.items():
                    if key.startswith("_"):
                        continue
                    f.write(f"  {key:.<38} {val}\n")
                f.write(f"{'='*60}\n\n")


# ---------------------------------------------------------------------------
# OUTPUT — FORMATOS VISUAIS
# ---------------------------------------------------------------------------

def print_card(fields: dict) -> None:
    """Formato clássico v3 — todos os campos."""
    print("=" * 65)
    print("  STRATEGYQUANT X — ADD INSTRUMENT (Axi Select Profile)")
    print("=" * 65)
    for key, val in fields.items():
        if key.startswith("_"):
            continue
        print(f"  {key:.<38} {val}")
    print("-" * 65)
    print("  METADADOS TÉCNICOS:")
    for key, val in fields.items():
        if key.startswith("_"):
            print(f"  {key[1:]:.<38} {val}")
    print("=" * 65)


def print_form(fields: dict) -> None:
    """
    Formato otimizado para copiar campo a campo no formulário SQX.
    Reproduz a disposição visual do print do utilizador.
    """
    # Ordem exata dos campos no formulário (esquerda → direita, topo → baixo)
    left_col = [
        ("Broker profile",           "dropdown", "Broker profile"),
        ("Data type",                "dropdown", "Data type"),
        ("Pip/Tick size *",          "number",   "Pip/Tick size"),
        ("Default spread * pips",    "number",   "Default spread * pips"),
        ("Order size multiplier",    "number",   "Order size multiplier"),
    ]
    right_col = [
        ("Instrument *",             "text",     "Instrument"),
        ("Description",              "text",     "Description"),
        ("Point value in $ *",       "number",   "Point value in $"),
        ("Pip/Tick step *",          "number",   "Pip/Tick step"),
        ("Default slippage * pips",  "number",   "Default slippage * pips"),
        ("Min distance",             "number",   "Min distance"),
        ("Order size step",          "number",   "Order size step"),
    ]
    commissions = [
        ("Default commissions model", "radio", "None"),
    ]
    swap = [
        ("Swap Use",                 "toggle",   ""),
        ("Swap type",                "dropdown", ""),
        ("Long ($/day)",             "number",   ""),
        ("Short ($/day)",            "number",   ""),
        ("Triple swap on",           "dropdown", ""),
        ("Rollout hour",             "number",   ""),
    ]

    # Mapeamento dos nomes do fields para os labels do formulário
    val = lambda k: fields.get(k, "")

    print()
    print("╔" + "═" * 71 + "╗")
    print("║" + "  STRATEGYQUANT X — ADD INSTRUMENT  ".center(71) + "║")
    print("║" + "  (copiar campo a campo para o formulário)  ".center(71) + "║")
    print("╠" + "═" * 71 + "╣")

    # Secção superior — duas colunas
    print("║  ┌─ COLUNA ESQUERDA ──────────────┐  ┌─ COLUNA DIREITA ─────────────────┐  ║")

    rows = max(len(left_col), len(right_col))
    for i in range(rows):
        l_label, l_type, l_key = left_col[i] if i < len(left_col) else ("", "", "")
        r_label, r_type, r_key = right_col[i] if i < len(right_col) else ("", "", "")

        l_val = val(l_key) if l_key else ""
        r_val = val(r_key) if r_key else ""

        l_str = f"{l_label:<25} →  {l_val}" if l_label else " " * 37
        r_str = f"{r_label:<25} →  {r_val}" if r_label else " " * 37

        print(f"║  │ {l_str:<35}│  │ {r_str:<35}│  ║")

    print("║  └─────────────────────────────────┘  └─────────────────────────────────┘  ║")
    print("╠" + "═" * 71 + "╣")

    # Commissions
    print("║  DEFAULT COMMISSIONS MODEL                                               ║")
    print(f"║    [●] None     [ ] Per trade    [ ] Percentage based                   ║")
    print(f"║    [ ] Size based    [ ] Stockpicker                                    ║")
    print("╠" + "═" * 71 + "╣")

    # Swap
    print("║  SWAP                                                                    ║")
    print(f"║    [●] Use                                                                ║")
    print(f"║    Swap type        →  {val('Swap type'):<45}║")
    print(f"║    Long ($/day)     →  {val('Swap Long ($/day)'):<45}║")
    print(f"║    Short ($/day)    →  {val('Swap Short ($/day)'):<45}║")
    print(f"║    Triple swap on   →  {val('Triple swap on'):<45}║")
    print(f"║    Rollout hour     →  {val('Rollout hour'):<45}║")
    print("╚" + "═" * 71 + "╝")
    print()

    # Resumo técnico rápido
    print("─" * 73)
    print("  RESUMO TÉCNICO (para conferência):")
    print(f"    Contract Size:      {val('_Contract Size'):<30}  Value per Pip: {val('_Value per Pip')}")
    print(f"    Leverage/Margin:    {val('_Leverage/Margin'):<30}  Quote→USD:    {val('_Rate to USD')}")
    print(f"    Quote Currency:     {val('_Quote Currency'):<30}  Base→USD:     {val('_Base Currency')}")
    print("─" * 73)
    print()


def print_compact(fields: dict) -> None:
    """Formato ultra-compacto — uma linha por campo, fácil copiar."""
    print()
    print("─" * 50)
    print("  SQX ADD INSTRUMENT — VALORES PARA COPIAR")
    print("─" * 50)
    order = [
        "Broker profile", "Data type", "Pip/Tick size", "Default spread * pips",
        "Order size multiplier", "Instrument", "Description", "Point value in $",
        "Pip/Tick step", "Default slippage * pips", "Min distance", "Order size step",
        "Default commissions model", "Swap Use", "Swap type", "Swap Long ($/day)",
        "Swap Short ($/day)", "Triple swap on", "Rollout hour",
    ]
    for key in order:
        if key in fields:
            print(f"  {key:<28} →  {fields[key]}")
    print("─" * 50)
    print()


def print_docs() -> None:
    print("""
┌─────────────────────────────────────────────────────────────────────────┐
│  DOCUMENTAÇÃO — POINT VALUE NO STRATEGYQUANT X                         │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  MODO QUOTE (default, recomendado, documentação oficial):               │
│    Point Value = Contract Size × Taxa(Quote Currency → USD)             │
│                                                                         │
│    Fontes:                                                              │
│    • strategyquant.com/forum/topic/3214-how-to-dont-forget-the-pt-val/  │
│    • strategyquant.com/forum/topic/5772-point-value-in/                 │
│    • quantmonitor.net/setting-point-value-tick-pip-step-size-for-cfds/  │
│                                                                         │
│  MODO BASE (interpretação alternativa):                                 │
│    Point Value = Contract Size × Taxa(Base Currency → USD)              │
│                                                                         │
│  EXEMPLO EURAUD (taxas: AUD/USD=0.65, EUR/USD=1.12):                  │
│    • Modo quote:  100.000 × 0.65 = 65.000  → pip = $6.50  ✓ (real)     │
│    • Modo base:   100.000 × 1.12 = 112.000 → pip = $11.20 ✗ (2x)       │
│                                                                         │
│  EXEMPLO USDJPY (taxa JPY/USD=0.0067):                                │
│    • Modo quote:  100.000 × 0.0067 = 670   → pip = $6.70  ✓ (real)    │
│    • Modo base:   100.000 × 1.00   = 100.000→ pip = $1.000 ✗ (150x)   │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
""")


def print_verify(result: dict) -> None:
    print(f"\n{'='*65}")
    print(f"  VERIFICAÇÃO: {result['symbol']}")
    print(f"{'='*65}")
    print(f"  Moeda base (1ª):        {result['base_ccy']}")
    print(f"  Moeda cotação (2ª):     {result['quote_ccy']}")
    print(f"  Taxa {result['quote_ccy']}/USD:         {result['rate']:.6f}")
    print(f"  Valor real do pip:      ${result['pip_value_real_usd']:.2f} USD")
    print(f"{'-'*65}")
    print(f"  MODO QUOTE (oficial):")
    print(f"    Point Value:          {result['pv_quote']}")
    print(f"    Pip calculado:        ${result['pip_value_quote_usd']:.2f} USD")
    print(f"    Diferença do real:    ${abs(result['pip_value_quote_usd'] - result['pip_value_real_usd']):.2f}")
    print(f"  MODO BASE (alternativo):")
    print(f"    Point Value:          {result['pv_base']}")
    print(f"    Pip calculado:        ${result['pip_value_base_usd']:.2f} USD")
    print(f"    Diferença do real:    ${abs(result['pip_value_base_usd'] - result['pip_value_real_usd']):.2f}")
    print(f"{'-'*65}")
    winner = "QUOTE (oficial)" if result['winner'] == "quote" else "BASE (alternativo)"
    print(f"  VENCEDOR: {winner}")
    print(f"{'='*65}\n")


# ---------------------------------------------------------------------------
# INTERFACE
# ---------------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(description="Axi Select → StrategyQuant X (v4)", add_help=False)
    parser.add_argument("symbols", nargs="*", help="Símbolos a consultar")
    parser.add_argument("--help", "-h", action="store_true")
    parser.add_argument("--list", "-l", action="store_true")
    parser.add_argument("--search", "-s", action="store_true")
    parser.add_argument("--json", "-j", action="store_true")
    parser.add_argument("--csv", "-c", action="store_true")
    parser.add_argument("--preset", "-p", action="store_true")
    parser.add_argument("--update-rates", "-u", action="store_true")
    parser.add_argument("--rates", "-r", action="store_true")
    parser.add_argument("--docs", "-d", action="store_true", help="Ver documentação sobre Point Value")
    parser.add_argument("--form", "-f", action="store_true", help="Formato formulário SQX (campo a campo)")
    parser.add_argument("--compact", "-m", action="store_true", help="Formato compacto (uma linha por campo)")
    parser.add_argument("--mode", choices=["quote", "base"], default="quote",
                        help="Modo de cálculo: quote (default, oficial) ou base (alternativo)")
    parser.add_argument("--verify", "-v", action="store_true",
                        help="Validar cálculo do Point Value contra valor real do pip")
    args = parser.parse_args()

    if args.docs:
        print_docs()
        return 0

    if args.help or (not args.symbols and not any([args.list, args.csv, args.json, args.preset, args.update_rates, args.rates])):
        parser.print_help()
        print("\nUse --docs para ver a documentação sobre Point Value.")
        print("Use --form para ver o formato otimizado para o formulário SQX.")
        print("Use --compact para ver o formato compacto (fácil copiar).")
        return 0

    if args.update_rates:
        global RATES
        RATES = update_rates_from_api()
        return 0

    if args.rates:
        print("Taxas de câmbio (Quote Currency → USD):")
        for ccy, rate in sorted(RATES.items()):
            if ccy != "USD":
                print(f"  {ccy:<6} {rate:.6f}")
        return 0

    instruments = parse_all()
    if not instruments:
        print("[ERRO] Nenhum instrumento encontrado no PDF.")
        return 1

    if args.csv:
        export_csv(instruments, CSV_PATH, args.mode)
        print(f"[OK] CSV exportado ({args.mode}): {CSV_PATH.resolve()}")
        print(f"     Total: {len(instruments)} instrumentos")
        return 0

    if args.json and not args.symbols:
        data = []
        for inst in sorted(instruments, key=lambda x: x.symbol):
            sqx = get_sqx_fields(inst, args.mode)
            data.append({
                "symbol": inst.symbol,
                "sqx_fields": {k: v for k, v in sqx.items() if not k.startswith("_")},
                "metadata": {k[1:]: v for k, v in sqx.items() if k.startswith("_")},
            })
        with open(JSON_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"[OK] JSON exportado ({args.mode}): {JSON_PATH.resolve()}")
        return 0

    if args.list:
        print(f"{'Símbolo':<18} {'Categoria':<20} {'Descrição'}")
        print("-" * 70)
        for inst in sorted(instruments, key=lambda x: x.symbol):
            print(f"{inst.symbol:<18} {inst.category:<20} {inst.description}")
        print(f"\nTotal: {len(instruments)} instrumentos | Modo: {args.mode}")
        return 0

    if args.preset and args.symbols:
        export_preset(instruments, PRESET_PATH, args.symbols, args.mode)
        print(f"[OK] Preset exportado ({args.mode}): {PRESET_PATH.resolve()}")
        return 0

    # Consulta de símbolos
    results = []
    for sym in args.symbols:
        query = sym.upper()
        matches = [i for i in instruments if i.symbol.upper() == query]
        if not matches and args.search:
            matches = [i for i in instruments if query in i.symbol.upper() or query in i.description.upper()]
        if not matches:
            matches = [i for i in instruments if query in i.symbol.upper()]
        results.extend(matches)

    if not results:
        print(f"[AVISO] Nenhum símbolo encontrado para: {', '.join(args.symbols)}")
        return 1

    if args.verify:
        for inst in results:
            print_verify(verify_calculation(inst))
        return 0

    for inst in results:
        fields = get_sqx_fields(inst, args.mode)
        if args.form:
            print_form(fields)
        elif args.compact:
            print_compact(fields)
        else:
            print_card(fields)
        print()

    return 0


if __name__ == "__main__":
    sys.exit(main())
