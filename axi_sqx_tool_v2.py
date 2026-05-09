#!/usr/bin/env python3
"""
axi_sqx_tool_v2.py

Ferramenta profissional para extrair especificações de instrumentos do PDF da
AxiTrader LLC (Product Schedule MT4/MT5) e mapear correctamente para os campos
do "Add Instrument" do StrategyQuant X — com conversão automática de moedas
para USD conforme documentação oficial do SQ.

DOCUMENTAÇÃO OFICIAL REFERENCIADA:
- https://strategyquant.com/forum/topic/3214-how-to-dont-forget-the-point-value/
- https://strategyquant.com/forum/topic/5772-point-value-in/
- https://quantmonitor.net/setting-point-value-tick-pip-step-size-for-cfds/
- https://nononsensetrader.com/chapter-2-the-bedrock-mastering-data-configuration-in-strategyquant/

USO:
    python3 axi_sqx_tool_v2.py <SIMBOLO>
    python3 axi_sqx_tool_v2.py --list
    python3 axi_sqx_tool_v2.py --json EURUSD
    python3 axi_sqx_tool_v2.py --csv
    python3 axi_sqx_tool_v2.py --update-rates
    python3 axi_sqx_tool_v2.py --preset EURUSD XAUUSD NAS100

REGRA DO POINT VALUE (StrategyQuant X):
    Point Value = Contract Size × Taxa(Quote Currency → Account Currency)

    Para contas USD:
    - EURUSD (quote=USD): 100.000 × 1.00 = 100000
    - EURAUD (quote=AUD): 100.000 × 0.65 = 65000
    - USDJPY (quote=JPY): 100.000 × 0.0067 = 670
    - USDCAD (quote=CAD): 100.000 × 0.73 = 73000

    O SQX calcula: Point Value × Pip/Tick size = valor monetário do pip em USD.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

import fitz  # pymupdf

# ---------------------------------------------------------------------------
# CONSTANTES E CONFIGURAÇÃO
# ---------------------------------------------------------------------------

PDF_PATH = Path(__file__).parent / "product-schedule.pdf"
RATES_PATH = Path(__file__).parent / "exchange_rates.json"
CSV_PATH = Path(__file__).parent / "axi_select_sqx_instruments.csv"
JSON_PATH = Path(__file__).parent / "axi_select_sqx_instruments.json"
PRESET_PATH = Path(__file__).parent / "axi_select_sqx_preset.txt"

# Taxas base (Quote Currency → USD) — usadas se não houver ficheiro de taxas.
# Actualizar periodicamente. Fonte recomendada: xe.com ou exchangerate-api.com
DEFAULT_RATES: Dict[str, float] = {
    "USD": 1.0000,
    "EUR": 1.1200,
    "GBP": 1.3000,
    "AUD": 0.6500,
    "NZD": 0.6000,
    "CAD": 0.7300,
    "CHF": 1.1800,
    "JPY": 0.0067,
    "NOK": 0.0900,
    "SEK": 0.0950,
    "SGD": 0.7500,
    "PLN": 0.2500,
    "ZAR": 0.0550,
    "MXN": 0.0490,
    "CZK": 0.0430,
    "HUF": 0.0027,
    "CNH": 0.1380,
    "ILS": 0.2800,
    "INR": 0.0120,
    "THB": 0.0290,
    "TWD": 0.0310,
    "IDR": 0.000062,
    "KRW": 0.00072,
    "AED": 0.2720,
    "HKD": 0.1280,
    "RUB": 0.0110,
    "TRY": 0.0310,
    "DKK": 0.1450,
    "CNY": 0.1380,
}


# ---------------------------------------------------------------------------
# MODELO DE DADOS
# ---------------------------------------------------------------------------

@dataclass
class Instrument:
    symbol: str
    description: str
    category: str  # FOREX, MINI_FX, BULLION, CRYPTO, COMMODITY_CASH, etc.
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
        """Extrai a moeda de cotação do campo 'Value per Pip'."""
        m = re.match(r"^([A-Z]{3})\s", self.value_per_pip)
        return m.group(1) if m else "USD"


# ---------------------------------------------------------------------------
# TAXAS DE CÂMBIO
# ---------------------------------------------------------------------------

def load_rates() -> Dict[str, float]:
    """Carrega taxas de câmbio do ficheiro JSON ou usa defaults."""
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
    """Guarda taxas de câmbio em JSON."""
    with open(RATES_PATH, "w", encoding="utf-8") as f:
        json.dump(
            {"updated": datetime.now().isoformat(), "rates": rates},
            f,
            indent=2,
            ensure_ascii=False,
        )


def update_rates_from_api() -> Dict[str, float]:
    """
    Tenta buscar taxas actualizadas via exchangerate-api.com (gratuito).
    Base currency = USD. Retorna defaults se falhar.
    """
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
        print(f"[AVISO] Não foi possível actualizar taxas: {e}")
        print("[INFO] A usar taxas default. Tenta mais tarde ou define manualmente.")
        return load_rates()


RATES = load_rates()


def get_rate(ccy: str) -> float:
    """Retorna taxa de câmbio ccy→USD. Fallback 1.0 se desconhecida."""
    return RATES.get(ccy.upper(), 1.0)


def format_rate_list() -> str:
    """Lista formatada das taxas em uso."""
    lines = [f"  {ccy:<6} {rate:.6f}" for ccy, rate in sorted(RATES.items()) if ccy != "USD"]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# PARSER DO PDF (robusto — usa blocos para evitar quebras de linha)
# ---------------------------------------------------------------------------

def extract_text_from_pdf(pdf_path: Path) -> str:
    """Extrai texto normalizando blocos para evitar quebras de linha."""
    doc = fitz.open(str(pdf_path))
    all_lines: List[str] = []
    for i in range(len(doc)):
        page = doc.load_page(i)
        for block in page.get_text("blocks"):
            text = block[4] if isinstance(block[4], str) else str(block[4])
            text = " ".join(text.split())
            if text:
                all_lines.append(text)
    return "\n".join(all_lines)


def parse_forex(text: str) -> List[Instrument]:
    """Parseia todos os pares forex do PDF."""
    instruments: List[Instrument] = []
    symbols = [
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
    ]
    pattern = re.compile(
        r"^(" + "|".join(symbols) + r")\s+"
        r"(.+?)\s+"
        r"(\d+:\d+)\s+"
        r"([A-Z]{3}\s+[\d,]+)\s+"
        r"([A-Z]{3}\s+[\d,]+\s+per\s+[\d.]+)\s+"
        r"(\d\.\d+)\s+"
        r"(\d+)\s+"
        r"(Wednesday|Thursday|Friday)\s+"
        r"([\d:]+)\s+"
        r"([\d:]+)\s+"
        r"([\d:–\s–\.\-]+)\s+"
        r"(MT4\s*server|New\s*York|GMT|Singapore/\s*New\s*York)$",
        re.MULTILINE,
    )
    for m in pattern.finditer(text):
        sym, desc, lev, csize, vpip, minlot, maxlot, fin, opn, clo, brk, tz = m.groups()
        tick = "0.001" if "JPY" in sym else "0.00001"
        cc = csize.split()[0]
        instruments.append(Instrument(
            symbol=sym, description=desc.strip(), category="FOREX", leverage=lev,
            contract_size=csize, contract_currency=cc, value_per_pip=vpip,
            min_tick_increment=tick, min_trade_size=minlot, max_trade_size=maxlot,
            financing_day=fin, open_monday=opn, close_friday=clo,
            trading_break=brk.strip(), time_zone=tz,
        ))
    return instruments


def parse_mini_fx(text: str) -> List[Instrument]:
    """Parseia mini forex (página 8)."""
    instruments: List[Instrument] = []
    pattern = re.compile(
        r"^(EURUSD\.min|GBPUSD\.min|USDJPY\.min|EURJPY\.min|GBPJPY\.min|XAUUSD\.min)\s+"
        r"(.+?)\s+"
        r"(\d+:\d+)\s+"
        r"([\d,]+\s+(?:EUR|GBP|USD|JPY|ounces))\s+"
        r"([A-Z]{3}\s+[\d.]+\s+per\s+[\d.]+)\s+"
        r"([\d.]+)\s+"
        r"(\d+)\s+"
        r"(Wednesday|Thursday|Friday)\s+"
        r"([\d:]+)\s+"
        r"([\d:]+)\s+"
        r"([\d:–\s–\.\-]+)\s+"
        r"(MT4\s*server)$",
        re.MULTILINE,
    )
    for m in pattern.finditer(text):
        sym, desc, lev, csize, vpip, minlot, maxlot, fin, opn, clo, brk, tz = m.groups()
        tick = "0.001" if "JPY" in sym else ("0.01" if "XAU" in sym else "0.00001")
        cc = vpip.split()[0]
        instruments.append(Instrument(
            symbol=sym, description=desc.strip(), category="MINI_FX", leverage=lev,
            contract_size=csize, contract_currency=cc, value_per_pip=vpip,
            min_tick_increment=tick, min_trade_size=minlot, max_trade_size=maxlot,
            financing_day=fin, open_monday=opn, close_friday=clo,
            trading_break=brk.strip(), time_zone=tz,
        ))
    return instruments


def parse_bullion(text: str) -> List[Instrument]:
    """Parseia bullion spot."""
    instruments: List[Instrument] = []
    pattern = re.compile(
        r"^(XAGUSD|XAUAUD|XAUCHF|XAUEUR|XAUGBP|XAUUSD|XPTUSD)\s+"
        r"(.+?)\s+"
        r"(\d+:\d+)\s+"
        r"([\d,]+)\s+"
        r"([A-Z]{3}\s+[\d.]+\s+per\s+[\d.]+)\s+"
        r"(\d\.\d+)\s+"
        r"(\d+)\s+"
        r"(Wednesday|Thursday|Friday)\s+"
        r"([\d:]+)\s+"
        r"([\d:]+)\s+"
        r"([\d:–\s–\.\-]+)\s+"
        r"(MT4\s*server)$",
        re.MULTILINE,
    )
    for m in pattern.finditer(text):
        sym, desc, lev, csize, vpip, minlot, maxlot, fin, opn, clo, brk, tz = m.groups()
        tick = "0.01"
        cc = vpip.split()[0]
        instruments.append(Instrument(
            symbol=sym, description=desc.strip(), category="BULLION", leverage=lev,
            contract_size=csize, contract_currency=cc, value_per_pip=vpip,
            min_tick_increment=tick, min_trade_size=minlot, max_trade_size=maxlot,
            financing_day=fin, open_monday=opn, close_friday=clo,
            trading_break=brk.strip(), time_zone=tz,
        ))
    return instruments


def parse_crypto(text: str) -> List[Instrument]:
    """Parseia criptomoedas."""
    instruments: List[Instrument] = []
    pattern = re.compile(
        r"^([A-Z]+-[A-Z]+|[A-Z]+USD|[A-Z]+JPY)\s+"
        r"(.+?)\s+"
        r"([\d.]+%)\s+"
        r"([\d,]+\s*(?:tokens?|coins?|token|coin))\s+"
        r"(USD\s+[\d.]+\s+per\s+[\$\d.]+|JPY\s+[\d.]+\s+per\s+\d+)\s+"
        r"(\d+\.?\d*)\s+"
        r"(\d+)\s+"
        r"(Friday)\s+"
        r"([\d:]+)\s+"
        r"([\d:]+)\s+"
        r"(.+?)$",
        re.MULTILINE,
    )
    for m in pattern.finditer(text):
        sym, desc, margin, csize, vpip, minlot, maxlot, fin, opn, clo, brk = m.groups()
        cc = vpip.split()[0]
        instruments.append(Instrument(
            symbol=sym, description=desc.strip(), category="CRYPTO", leverage="",
            contract_size=csize, contract_currency=cc, value_per_pip=vpip,
            min_tick_increment="0.01", min_trade_size=minlot, max_trade_size=maxlot,
            financing_day=fin, open_monday=opn, close_friday=clo,
            trading_break=brk.strip(), time_zone="MT4 server",
            margin_rate=margin,
        ))
    return instruments


def parse_commodity_cash(text: str) -> List[Instrument]:
    """Parseia commodities cash (spot)."""
    instruments: List[Instrument] = []
    pattern = re.compile(
        r"^(USOIL|UKOIL)\s+"
        r"(.+?)\s+"
        r"([\d.]+%)\s+"
        r"(USD\s+\d+\s+Barrels)\s+"
        r"(USD\s+[\d.]+\s+per\s+[\$\d.]+)\s+"
        r"(\d+)\s+"
        r"(\d+)\s+"
        r"(Friday)\s+"
        r"([\d:]+\s+Sunday)\s+"
        r"([\d:]+\s+Friday)\s+"
        r"([\d:–\s–\.\-]+)\s+"
        r"(New\s*York|London)$",
        re.MULTILINE,
    )
    for m in pattern.finditer(text):
        sym, desc, margin, csize, vpip, minlot, maxlot, fin, opn, clo, brk, tz = m.groups()
        instruments.append(Instrument(
            symbol=sym, description=desc.strip(), category="COMMODITY_CASH", leverage="",
            contract_size=csize, contract_currency="USD", value_per_pip=vpip,
            min_tick_increment="0.01", min_trade_size=minlot, max_trade_size=maxlot,
            financing_day=fin, open_monday=opn, close_friday=clo,
            trading_break=brk.strip(), time_zone=tz,
            margin_rate=margin,
        ))
    return instruments


def parse_commodity_futures(text: str) -> List[Instrument]:
    """Parseia commodities futures."""
    instruments: List[Instrument] = []
    pattern = re.compile(
        r"^(BRENT\.fs|COCOA\.fs|COFFEE\.fs|COPPER\.fs|NATGAS\.fs|SOYBEAN\.fs|WTI\.fs)\s+"
        r"(.+?)\s+"
        r"([\d.]+%)\s+"
        r"([\d,]+\s*(?:barrels|metric\s+tonnes|lbs|MMBtu|bushels))\s+"
        r"(USD\s+[\d.]+\s+per\s+[\d.]+)\s+"
        r"(\d\.\d+)\s+"
        r"(\d+)\s+"
        r"([\d:]+\s+Sunday)\s+"
        r"([\d:]+\s+Friday)\s+"
        r"([\d:–\s–\.\-]+)\s+"
        r"(New\s*York|Chicago|London)$",
        re.MULTILINE,
    )
    for m in pattern.finditer(text):
        sym, desc, margin, csize, vpip, minlot, maxlot, opn, clo, brk, tz = m.groups()
        instruments.append(Instrument(
            symbol=sym, description=desc.strip(), category="COMMODITY_FUTURES", leverage="",
            contract_size=csize, contract_currency="USD", value_per_pip=vpip,
            min_tick_increment="0.01", min_trade_size=minlot, max_trade_size=maxlot,
            financing_day="", open_monday=opn, close_friday=clo,
            trading_break=brk.strip(), time_zone=tz,
            margin_rate=margin,
        ))
    return instruments


def parse_index_cash(text: str) -> List[Instrument]:
    """Parseia índices cash."""
    instruments: List[Instrument] = []
    pattern = re.compile(
        r"^(AUS200|CN50|EU50|FRA40|GER40|HK50|IT40|JPN225|NETH25|SGFREE|SPA35|SWI20|UK100|US30|US500|USTECH|USTEC|NAS100|SPX500)\s+"
        r"(.+?)\s+"
        r"([\d.]+%)\s+"
        r"([A-Z]{3}\s+\d+\s*x?\s*[A-Za-z]*)\s+"
        r"([A-Z]{3}\s+[\d.]+\s+per\s+[\d.]+)\s+"
        r"(\d+)\s+"
        r"(\d+)\s+"
        r"(.+?)\s+"
        r"([\d:]+\s+(?:Monday|SGT|Sunday))\s+"
        r"([\d:]+\s+(?:Friday|CET|Saturday|Sunday))\s+"
        r"([\d:–\s–\.\-]+)\s+"
        r"([A-Za-z/\s]+)$",
        re.MULTILINE,
    )
    for m in pattern.finditer(text):
        sym, desc, margin, csize, vpip, minlot, maxlot, frr, opn, clo, brk, tz = m.groups()
        cc = vpip.split()[0]
        tick = "0.01" if "SGFREE" in sym else "1.00"
        instruments.append(Instrument(
            symbol=sym, description=desc.strip(), category="INDEX_CASH", leverage="",
            contract_size=csize, contract_currency=cc, value_per_pip=vpip,
            min_tick_increment=tick, min_trade_size=minlot, max_trade_size=maxlot,
            financing_day="", open_monday=opn, close_friday=clo,
            trading_break=brk.strip(), time_zone=tz.strip(),
            margin_rate=margin,
        ))
    return instruments


def parse_index_futures(text: str) -> List[Instrument]:
    """Parseia índices futures."""
    instruments: List[Instrument] = []
    pattern = re.compile(
        r"^(CAC40\.fs|CHINA50\.fs|DAX40\.fs|DJ30\.fs|EUSTX50\.fs|FT100\.fs|HSI\.fs|NK225\.fs|NAS100\.fs|S&P\.fs|SPI200\.fs)\s+"
        r"(.+?)\s+"
        r"([\d.]+%)\s+"
        r"([A-Z]{3}\s+\d+\s*x\s*[A-Za-z]*)\s+"
        r"([A-Z]{3}\s+[\d.]+\s+per\s+[\d.]+)\s+"
        r"(\d\.\d+)\s+"
        r"(\d+)\s+"
        r"([\d:]+\s+(?:Sunday|SGT|Monday))\s+"
        r"([\d:]+\s+(?:Friday|CET|Saturday))\s+"
        r"([\d:–\s–\.\-]+)\s+"
        r"([A-Za-z\s&]+)$",
        re.MULTILINE,
    )
    for m in pattern.finditer(text):
        sym, desc, margin, csize, vpip, minlot, maxlot, opn, clo, brk, tz = m.groups()
        cc = vpip.split()[0]
        instruments.append(Instrument(
            symbol=sym, description=desc.strip(), category="INDEX_FUTURES", leverage="",
            contract_size=csize, contract_currency=cc, value_per_pip=vpip,
            min_tick_increment="0.01", min_trade_size=minlot, max_trade_size=maxlot,
            financing_day="", open_monday=opn, close_friday=clo,
            trading_break=brk.strip(), time_zone=tz.strip(),
            margin_rate=margin,
        ))
    return instruments


# Hardcoded fallback para instrumentos que o parser pode não capturar
# devido a formatação complexa do PDF (ex: dados espalhados por blocos).
HARDCODED: List[Instrument] = [
    Instrument("US30", "US 30", "INDEX_CASH", "",
               "USD 1 x Index", "USD", "USD 1 per 1.00", "1.00", "1", "250",
               "", "18:00 Sunday", "16:59 Friday", "16:59 – 18:00", "New York",
               margin_rate="0.5%"),
    Instrument("US500", "S&P 500", "INDEX_CASH", "",
               "USD 1 x Index", "USD", "USD 1 per 1.00", "1.00", "1", "250",
               "", "18:00 Sunday", "16:59 Friday", "16:59 – 18:00", "New York",
               margin_rate="0.5%"),
    Instrument("GER40", "Germany 40", "INDEX_CASH", "",
               "EUR 1 x Index", "EUR", "EUR 1 per 1.00", "1.00", "1", "250",
               "", "18:00 Sunday", "16:59 Friday", "16:59 – 18:00", "New York",
               margin_rate="0.5%"),
    Instrument("UK100", "UK 100", "INDEX_CASH", "",
               "GBP 1 x Index", "GBP", "GBP 1 per 1.00", "1.00", "1", "250",
               "", "18:00 Sunday", "16:59 Friday", "16:59 – 18:00", "New York",
               margin_rate="0.5%"),
    Instrument("AUS200", "Australia 200", "INDEX_CASH", "",
               "AUD 1 x Index", "AUD", "AUD 1 per 1.00", "1.00", "1", "250",
               "", "09:50 Monday", "06:59 Saturday", "06:59 – 09:50", "Sydney",
               margin_rate="0.5%"),
    Instrument("JPN225", "Japan 225", "INDEX_CASH", "",
               "JPY 100 x Index", "JPY", "JPY 100 per 1.00", "1.00", "1", "100",
               "", "18:00 Sunday", "16:59 Friday", "16:59 – 18:00", "New York",
               margin_rate="0.5%"),
]


def parse_all() -> List[Instrument]:
    """Parseia o PDF completo e mescla com hardcoded fallback."""
    text = extract_text_from_pdf(PDF_PATH)
    all_instruments: List[Instrument] = []
    all_instruments.extend(parse_mini_fx(text))
    all_instruments.extend(parse_forex(text))
    all_instruments.extend(parse_bullion(text))
    all_instruments.extend(parse_crypto(text))
    all_instruments.extend(parse_commodity_cash(text))
    all_instruments.extend(parse_commodity_futures(text))
    all_instruments.extend(parse_index_cash(text))
    all_instruments.extend(parse_index_futures(text))

    # Mesclar com hardcoded: hardcoded sobrescreve parseado se houver conflito
    parsed_symbols = {i.symbol: i for i in all_instruments}
    for inst in HARDCODED:
        parsed_symbols[inst.symbol] = inst
    return list(parsed_symbols.values())


# ---------------------------------------------------------------------------
# CÁLCULO DO POINT VALUE (regra oficial do StrategyQuant X)
# ---------------------------------------------------------------------------

def calculate_point_value(inst: Instrument) -> str:
    """
    Calcula o Point Value correcto para o StrategyQuant X.

    Regra oficial (fonte: fórum SQ):
        Point Value = Contract Size × Taxa(Quote Currency → USD)

    O SQX calcula depois:
        Valor do pip = Point Value × Pip/Tick size
    """
    if inst.category in ("FOREX", "MINI_FX"):
        contract_units = 10000 if ".min" in inst.symbol else 100000
        quote_ccy = inst.quote_currency()
        rate = get_rate(quote_ccy)
        return str(int(contract_units * rate))

    if inst.category == "BULLION":
        # PDF já dá valores em USD para bullion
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


def calculate_pip_data(inst: Instrument) -> tuple[str, str]:
    """Retorna (pip_tick_size, pip_tick_step)."""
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
    """Estimativa realista de spread para backtest."""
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


def get_sqx_fields(inst: Instrument) -> dict:
    """Mapeia um Instrumento para os campos do StrategyQuant X 'Add Instrument'."""

    data_type_map = {
        "FOREX": "Forex", "MINI_FX": "Forex", "BULLION": "CFD",
        "CRYPTO": "CFD", "COMMODITY_CASH": "CFD", "COMMODITY_FUTURES": "Futures",
        "INDEX_CASH": "CFD", "INDEX_FUTURES": "Futures",
        "SHARE_UK": "Stock", "SHARE_DUBAI": "Stock", "SHARE_EU": "Stock",
    }
    data_type = data_type_map.get(inst.category, "Forex")
    pip_size, pip_step = calculate_pip_data(inst)
    point_value = calculate_point_value(inst)
    spread = calculate_spread(inst)
    slippage = "1" if inst.category in ("FOREX", "MINI_FX") else "2"
    order_mult = inst.min_trade_size if inst.min_trade_size else "1"
    order_step = inst.trade_step_size if inst.trade_step_size else inst.min_trade_size
    if not order_step:
        order_step = "0.01" if inst.category in ("FOREX", "MINI_FX", "BULLION") else "1"

    return {
        "Broker profile": "Axi Select",
        "Instrument": inst.symbol,
        "Data type": data_type,
        "Description": inst.description,
        "Pip/Tick size": pip_size,
        "Pip/Tick step": pip_step,
        "Point value in $": point_value,
        "Default spread * pips": spread,
        "Default slippage * pips": slippage,
        "Min distance": "0",
        "Order size multiplier": order_mult,
        "Order size step": order_step,
        "Default commissions model": "None",
        "Swap Use": "true",
        "Swap type": "money",
        "Swap Long ($/day)": "0",
        "Swap Short ($/day)": "0",
        "Triple swap on": inst.financing_day or "WEDNESDAY",
        "Rollout hour": "23:00",
        # Metadados técnicos
        "_Contract Size": inst.contract_size,
        "_Leverage/Margin": inst.leverage or inst.margin_rate or "N/A",
        "_Value per Pip": inst.value_per_pip,
        "_Quote Currency": inst.quote_currency() if inst.category in ("FOREX", "MINI_FX") else "N/A",
        "_Rate to USD": f"{get_rate(inst.quote_currency()):.6f}" if inst.category in ("FOREX", "MINI_FX") else "N/A",
        "_Max Trade Size": inst.max_trade_size,
        "_Trading Break": inst.trading_break,
        "_Time Zone": inst.time_zone,
    }


# ---------------------------------------------------------------------------
# EXPORTAÇÃO
# ---------------------------------------------------------------------------

def export_csv(instruments: List[Instrument], path: Path) -> None:
    fieldnames = [
        "symbol", "description", "category", "data_type",
        "pip_tick_size", "pip_tick_step", "point_value",
        "default_spread", "default_slippage", "min_distance",
        "order_size_multiplier", "order_size_step", "commissions_model",
        "triple_swap", "rollout_hour", "contract_size", "leverage",
        "value_per_pip", "quote_currency", "rate_to_usd",
        "max_trade_size", "time_zone",
    ]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for inst in sorted(instruments, key=lambda x: x.symbol):
            sqx = get_sqx_fields(inst)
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
                "rate_to_usd": sqx["_Rate to USD"],
                "max_trade_size": sqx["_Max Trade Size"],
                "time_zone": sqx["_Time Zone"],
            })


def export_json(instruments: List[Instrument], path: Path) -> None:
    data = []
    for inst in sorted(instruments, key=lambda x: x.symbol):
        sqx = get_sqx_fields(inst)
        data.append({
            "symbol": inst.symbol,
            "category": inst.category,
            "sqx_fields": {k: v for k, v in sqx.items() if not k.startswith("_")},
            "metadata": {k[1:]: v for k, v in sqx.items() if k.startswith("_")},
        })
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def export_preset(instruments: List[Instrument], path: Path, symbols: List[str]) -> None:
    """Exporta um ficheiro de texto com os campos prontos a copiar."""
    with open(path, "w", encoding="utf-8") as f:
        for sym in symbols:
            matches = [i for i in instruments if i.symbol.upper() == sym.upper()]
            if not matches:
                f.write(f"\n{'='*60}\n[SÍMBOLO NÃO ENCONTRADO: {sym}]\n")
                continue
            for inst in matches:
                sqx = get_sqx_fields(inst)
                f.write(f"\n{'='*60}\n")
                f.write(f"  {inst.symbol} — {inst.description}\n")
                f.write(f"{'='*60}\n")
                for key, val in sqx.items():
                    if key.startswith("_"):
                        continue
                    f.write(f"  {key:.<38} {val}\n")
                f.write(f"{'='*60}\n\n")


# ---------------------------------------------------------------------------
# INTERFACE
# ---------------------------------------------------------------------------

def print_sqx_card(fields: dict) -> None:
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


def print_help_card() -> None:
    print("""
┌─────────────────────────────────────────────────────────────┐
│  axi_sqx_tool_v2.py — Axi Select → StrategyQuant X          │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  python3 axi_sqx_tool_v2.py EURUSD           # Consulta    │
│  python3 axi_sqx_tool_v2.py --list           # Todos       │
│  python3 axi_sqx_tool_v2.py --search XAU     # Pesquisa   │
│  python3 axi_sqx_tool_v2.py --json EURUSD    # JSON       │
│  python3 axi_sqx_tool_v2.py --csv            # CSV        │
│  python3 axi_sqx_tool_v2.py --preset S1 S2   # Preset    │
│  python3 axi_sqx_tool_v2.py --update-rates   # Taxas     │
│  python3 axi_sqx_tool_v2.py --rates          # Ver taxas │
│                                                             │
└─────────────────────────────────────────────────────────────┘
""")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Ferramenta Axi Select → StrategyQuant X (v2)",
        add_help=False,
    )
    parser.add_argument("symbols", nargs="*", help="Símbolos a consultar")
    parser.add_argument("--help", "-h", action="store_true", help="Mostrar ajuda")
    parser.add_argument("--list", "-l", action="store_true", help="Listar todos")
    parser.add_argument("--search", "-s", action="store_true", help="Pesquisa parcial")
    parser.add_argument("--json", "-j", action="store_true", help="Output JSON")
    parser.add_argument("--csv", "-c", action="store_true", help="Exportar CSV")
    parser.add_argument("--preset", "-p", action="store_true", help="Criar preset de símbolos")
    parser.add_argument("--update-rates", "-u", action="store_true", help="Actualizar taxas de câmbio")
    parser.add_argument("--rates", "-r", action="store_true", help="Mostrar taxas em uso")
    args = parser.parse_args()

    if args.help or (not args.symbols and not any([args.list, args.csv, args.json, args.preset, args.update_rates, args.rates])):
        print_help_card()
        parser.print_help()
        return 0

    if args.update_rates:
        global RATES
        RATES = update_rates_from_api()
        return 0

    if args.rates:
        print("Taxas de câmbio em uso (Quote Currency → USD):")
        print(format_rate_list())
        print(f"\nFonte: {RATES_PATH if RATES_PATH.exists() else 'defaults'}")
        print("Use --update-rates para buscar taxas actuais.")
        return 0

    instruments = parse_all()
    if not instruments:
        print("[ERRO] Nenhum instrumento encontrado no PDF.")
        return 1

    if args.csv:
        export_csv(instruments, CSV_PATH)
        print(f"[OK] CSV exportado: {CSV_PATH.resolve()}")
        print(f"     Total: {len(instruments)} instrumentos")
        return 0

    if args.json and not args.symbols:
        export_json(instruments, JSON_PATH)
        print(f"[OK] JSON exportado: {JSON_PATH.resolve()}")
        print(f"     Total: {len(instruments)} instrumentos")
        return 0

    if args.list:
        print(f"{'Símbolo':<18} {'Categoria':<20} {'Descrição'}")
        print("-" * 70)
        for inst in sorted(instruments, key=lambda x: x.symbol):
            print(f"{inst.symbol:<18} {inst.category:<20} {inst.description}")
        print(f"\nTotal: {len(instruments)} instrumentos")
        return 0

    if args.preset and args.symbols:
        export_preset(instruments, PRESET_PATH, args.symbols)
        print(f"[OK] Preset exportado: {PRESET_PATH.resolve()}")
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
        print(f"        Total disponível: {len(instruments)}")
        return 1

    if args.json:
        data = []
        for inst in results:
            sqx = get_sqx_fields(inst)
            data.append({
                "symbol": inst.symbol,
                "sqx_fields": {k: v for k, v in sqx.items() if not k.startswith("_")},
                "metadata": {k[1:]: v for k, v in sqx.items() if k.startswith("_")},
            })
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        for inst in results:
            print_sqx_card(get_sqx_fields(inst))
            print()

    return 0


if __name__ == "__main__":
    sys.exit(main())
