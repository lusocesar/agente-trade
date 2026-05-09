#!/usr/bin/env python3
"""
axi_sqx_instrument_tool.py

Ferramenta para extrair especificações de instrumentos do PDF da AxiTrader LLC
(Product Schedule MT4/MT5) e mapear para os campos do "Add Instrument"
do StrategyQuant X.

Uso:
    python3 axi_sqx_instrument_tool.py <SIMBOLO>
    python3 axi_sqx_instrument_tool.py --list
    python3 axi_sqx_instrument_tool.py --json EURUSD
"""

import sys
import json
import re
import fitz  # pymupdf
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import Optional, List, Dict

PDF_PATH = Path(__file__).parent / "product-schedule.pdf"

# Taxas de câmbio aproximadas (Quote Currency → USD) — atualizar conforme mercado.
# Fonte: necessário para calcular o Point Value correto no StrategyQuant X
# quando a moeda de cotação não é USD. Ver:
#   https://strategyquant.com/forum/topic/3214-how-to-dont-forget-the-point-value/
RATES_TO_USD = {
    "USD": 1.000,
    "EUR": 1.120,
    "GBP": 1.300,
    "AUD": 0.650,
    "NZD": 0.600,
    "CAD": 0.730,
    "CHF": 1.180,
    "JPY": 0.0067,
    "NOK": 0.090,
    "SEK": 0.095,
    "SGD": 0.750,
    "PLN": 0.250,
    "ZAR": 0.055,
    "MXN": 0.049,
    "CZK": 0.043,
    "HUF": 0.0027,
    "CNH": 0.138,
    "ILS": 0.280,
    "INR": 0.012,
    "THB": 0.029,
    "TWD": 0.031,
    "IDR": 0.000062,
    "KRW": 0.00072,
    "AED": 0.272,
    "HKD": 0.128,
    "RUB": 0.011,
    "TRY": 0.031,
    "DKK": 0.145,
    "CNH": 0.138,
}

def get_quote_currency(value_per_pip: str) -> str:
    """Extrai a moeda de cotação do campo 'Value per Pip' (ex: 'AUD 10 per 0.0001' → AUD)."""
    m = re.match(r"^([A-Z]{3})\s", value_per_pip)
    return m.group(1) if m else "USD"

def get_fx_point_value(contract_size_units: int, quote_currency: str) -> str:
    """Calcula o Point Value em USD para pares forex.
    Fórmula: contract_size × taxa(quote_currency → USD)
    Ref: StrategyQuant forum — 'Don't forget the point value!'
    """
    rate = RATES_TO_USD.get(quote_currency, 1.0)
    return str(int(contract_size_units * rate))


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


# Dados hardcoded dos principais instrumentos do projeto EApacksMT5,
# extraídos manualmente do PDF da Axi Select (páginas 8-17).
HARDCODED_INSTRUMENTS: List[Instrument] = [
    # === MINI FX ===
    Instrument("EURUSD.min", "Euro vs US Dollar (Mini)", "MINI_FX", "1000:1",
               "10,000 EUR", "USD", "USD 1 per 0.0001", "0.00001", "0.01", "500",
               "Wednesday", "0:01", "23:58", "23:59 – 00.01", "MT4 server"),
    Instrument("GBPUSD.min", "British Pound vs US Dollar (Mini)", "MINI_FX", "1000:1",
               "10,000 GBP", "USD", "USD 1 per 0.0001", "0.00001", "0.01", "500",
               "Wednesday", "0:01", "23:58", "23:59 – 00.01", "MT4 server"),
    Instrument("USDJPY.min", "US Dollar vs Japanese Yen (Mini)", "MINI_FX", "1000:1",
               "10,000 USD", "JPY", "JPY 100 per 0.01", "0.001", "0.01", "500",
               "Wednesday", "0:01", "23:58", "23:59 – 00.01", "MT4 server"),
    Instrument("EURJPY.min", "Euro vs Japanese Yen (Mini)", "MINI_FX", "1000:1",
               "10,000 EUR", "JPY", "JPY 100 per 0.01", "0.001", "0.01", "500",
               "Wednesday", "0:01", "23:58", "23:59 – 00.01", "MT4 server"),
    Instrument("GBPJPY.min", "British Pound vs Japanese Yen (Mini)", "MINI_FX", "1000:1",
               "10,000 GBP", "JPY", "JPY 100 per 0.01", "0.001", "0.01", "500",
               "Wednesday", "0:01", "23:58", "23:59 – 00.01", "MT4 server"),
    Instrument("XAUUSD.min", "Gold vs US Dollar (Mini)", "MINI_FX", "1000:1",
               "10 ounces", "USD", "USD 10 per 1.00", "0.01", "0.01", "250",
               "Wednesday", "1:01", "23:58", "23:59 – 01:01", "MT4 server"),

    # === FOREX MAJORS / STANDARD ===
    Instrument("EURUSD", "Euro vs US Dollar", "FOREX", "1000:1",
               "EUR 100,000", "EUR", "USD 10 per 0.0001", "0.00001", "0.01", "100",
               "Wednesday", "00:01", "23:58", "23:59 – 00.01", "MT4 server"),
    Instrument("GBPUSD", "British Pound vs US Dollar", "FOREX", "1000:1",
               "GBP 100,000", "GBP", "USD 10 per 0.0001", "0.00001", "0.01", "100",
               "Wednesday", "00:01", "23:58", "23:59 – 00.01", "MT4 server"),
    Instrument("USDJPY", "US Dollar vs Japanese Yen", "FOREX", "1000:1",
               "USD 100,000", "USD", "JPY 1000 per 0.01", "0.001", "0.01", "100",
               "Wednesday", "00:01", "23:58", "23:59 – 00.01", "MT4 server"),
    Instrument("AUDUSD", "Australian Dollar vs US Dollar", "FOREX", "1000:1",
               "AUD 100,000", "AUD", "USD 10 per 0.0001", "0.00001", "0.01", "100",
               "Wednesday", "00:01", "23:58", "23:59 – 00.01", "MT4 server"),
    Instrument("USDCAD", "US Dollar vs Canadian Dollar", "FOREX", "1000:1",
               "USD 100,000", "USD", "CAD 10 per 0.0001", "0.00001", "0.01", "100",
               "Thursday", "00:01", "23:58", "23:59 – 00.01", "MT4 server"),
    Instrument("EURJPY", "Euro vs Japanese Yen", "FOREX", "1000:1",
               "EUR 100,000", "EUR", "JPY 1000 per 0.01", "0.001", "0.01", "50",
               "Wednesday", "00:01", "23:58", "23:59 – 00.01", "MT4 server"),
    Instrument("GBPJPY", "British Pound vs Japanese Yen", "FOREX", "1000:1",
               "GBP 100,000", "GBP", "JPY 1000 per 0.01", "0.001", "0.01", "100",
               "Wednesday", "00:01", "23:58", "23:59 – 00.01", "MT4 server"),
    Instrument("EURGBP", "Euro vs British Pound", "FOREX", "1000:1",
               "EUR 100,000", "EUR", "GBP 10 per 0.0001", "0.00001", "0.01", "50",
               "Wednesday", "00:01", "23:58", "23:59 – 00.01", "MT4 server"),
    Instrument("USDCHF", "US Dollar vs Swiss Franc", "FOREX", "1000:1",
               "USD 100,000", "USD", "CHF 10 per 0.0001", "0.00001", "0.01", "100",
               "Wednesday", "00:01", "23:58", "23:59 – 00.01", "MT4 server"),

    # === BULLION SPOT ===
    Instrument("XAUUSD", "Gold vs US Dollar", "BULLION", "1000:1",
               "100", "USD", "USD 100 per 1.00", "0.01", "0.01", "20",
               "Wednesday", "01:01", "23:58", "23:59 – 01:01", "MT4 server"),
    Instrument("XAGUSD", "Silver vs US Dollars", "BULLION", "1000:1",
               "5,000", "USD", "USD 500 per 0.1", "0.01", "0.01", "20",
               "Wednesday", "01:01", "23:58", "23:59 – 01:01", "MT4 server"),
    Instrument("XAUEUR", "Gold vs Euro", "BULLION", "1000:1",
               "100", "EUR", "EUR 100 per 1.00", "0.01", "0.01", "20",
               "Wednesday", "01:01", "23:58", "23:59 – 01:01", "MT4 server"),
    Instrument("XAUGBP", "Gold vs British Pound", "BULLION", "1000:1",
               "100", "GBP", "GBP 100 per 1.00", "0.01", "0.01", "20",
               "Wednesday", "01:01", "23:58", "23:59 – 01:01", "MT4 server"),
    Instrument("XAUAUD", "Gold vs Australian Dollar", "BULLION", "1000:1",
               "100", "AUD", "AUD 100 per 1.00", "0.01", "0.01", "20",
               "Wednesday", "01:01", "23:58", "23:59 – 01:01", "MT4 server"),
    Instrument("XAUCHF", "Gold vs Swiss Franc", "BULLION", "1000:1",
               "100", "CHF", "CHF 100 per 1.00", "0.01", "0.01", "20",
               "Wednesday", "01:01", "23:58", "23:59 – 01:01", "MT4 server"),
    Instrument("XPTUSD", "Platinum vs US Dollar", "BULLION", "500:1",
               "100", "USD", "USD 100 per 1.00", "0.01", "0.01", "10",
               "Wednesday", "01:01", "23:58", "23:59 – 01:01", "MT4 server"),

    # === INDEX CASH (principais) ===
    Instrument("NAS100", "Nasdaq 100", "INDEX_CASH", "",
               "USD 1 x Index", "USD", "USD 1 per 1.00", "0.01", "1", "250",
               "", "18:00 Sunday", "16:59 Friday", "16:59 – 18:00", "New York"),
    Instrument("US30", "US 30", "INDEX_CASH", "",
               "USD 1 x Index", "USD", "USD 1 per 1.00", "0.01", "1", "250",
               "", "18:00 Sunday", "16:59 Friday", "16:59 – 18:00", "New York"),
    Instrument("US500", "S&P 500", "INDEX_CASH", "",
               "USD 1 x Index", "USD", "USD 1 per 1.00", "0.01", "1", "250",
               "", "18:00 Sunday", "16:59 Friday", "16:59 – 18:00", "New York"),
    Instrument("GER40", "Germany 40", "INDEX_CASH", "",
               "EUR 1 x Index", "EUR", "EUR 1 per 1.00", "0.01", "1", "250",
               "", "18:00 Sunday", "16:59 Friday", "16:59 – 18:00", "New York"),
    Instrument("UK100", "UK 100", "INDEX_CASH", "",
               "GBP 1 x Index", "GBP", "GBP 1 per 1.00", "0.01", "1", "250",
               "", "18:00 Sunday", "16:59 Friday", "16:59 – 18:00", "New York"),
    Instrument("AUS200", "Australia 200", "INDEX_CASH", "",
               "AUD 1 x Index", "AUD", "AUD 1 per 1.00", "0.01", "1", "250",
               "", "09:50 Monday", "06:59 Saturday", "06:59 – 09:50", "Sydney"),
    Instrument("JPN225", "Japan 225", "INDEX_CASH", "",
               "JPY 100 x Index", "JPY", "JPY 100 per 1.00", "0.01", "1", "100",
               "", "18:00 Sunday", "16:59 Friday", "16:59 – 18:00", "New York"),

    # === INDEX FUTURES (principais) ===
    Instrument("NAS100.fs", "Nasdaq 100 E-mini Futures CFD", "INDEX_FUTURES", "",
               "USD 20 x Index", "USD", "USD 20 per 1.00", "0.01", "0.01", "10",
               "", "18:00 Sunday", "16:59 Friday", "16:15 - 16:30 / 16:59 - 18:00", "New York"),
    Instrument("DJ30.fs", "Dow E-mini Futures CFD", "INDEX_FUTURES", "",
               "USD 5 x Index", "USD", "USD 5 per 1.00", "0.01", "0.01", "10",
               "", "18:00 Sunday", "16:59 Friday", "16:15 - 16:30 / 16:59 - 18:00", "New York"),
    Instrument("S&P.fs", "S&P 500 E-mini Futures CFD", "INDEX_FUTURES", "",
               "USD 50 x Index", "USD", "USD 50 per 1.00", "0.01", "0.01", "10",
               "", "18:00 Sunday", "16:59 Friday", "16:15 - 16:30 / 16:59 - 18:00", "New York"),
    Instrument("DAX40.fs", "DAX Futures CFD", "INDEX_FUTURES", "",
               "EUR 25 x Index", "EUR", "EUR 25 per 1.00", "0.01", "0.01", "10",
               "", "08:15 SGT Monday", "21:59 CET Friday", "21:59 CET - 08:15 SGT", "Frankfurt & Singapore"),
    Instrument("FT100.fs", "FTSE 100 Futures CFD", "INDEX_FUTURES", "",
               "GBP 10 x Index", "GBP", "GBP 10 per 1.00", "0.01", "0.01", "10",
               "", "01:00 Monday", "20:59 Friday", "20:59 - 01:00", "London"),

    # === COMMODITY CASH ===
    Instrument("USOIL", "US Crude Oil", "COMMODITY_CASH", "",
               "USD 10 Barrels", "USD", "USD 0.10 per $0.01", "0.01", "1", "400",
               "Friday", "18:00 Sunday", "16:59 Friday", "16:59 - 18:00", "New York"),
    Instrument("UKOIL", "UK Crude Oil", "COMMODITY_CASH", "",
               "USD 10 Barrels", "USD", "USD 0.10 per $0.01", "0.01", "1", "400",
               "Friday", "18:00 Sunday", "16:59 Friday", "18:00 - 20:00", "New York"),

    # === COMMODITY FUTURES ===
    Instrument("WTI.fs", "WTI Crude Oil Futures CFD", "COMMODITY_FUTURES", "",
               "1,000 barrels", "USD", "USD 100 per 0.10", "0.01", "0.01", "10",
               "", "18:00 Sunday", "16:59 Friday", "16:59 - 18:00", "New York"),
    Instrument("BRENT.fs", "Brent Crude Futures CFD", "COMMODITY_FUTURES", "",
               "1,000 barrels", "USD", "USD 100 per 0.10", "0.01", "0.01", "10",
               "", "18:00 Sunday", "16:59 Friday", "18:00 - 20:00", "New York"),
]


def extract_all_text(pdf_path: Path) -> str:
    """Extrai texto do PDF usando blocos para preservar linhas quebradas."""
    doc = fitz.open(str(pdf_path))
    pages_text = []
    for i in range(len(doc)):
        page = doc.load_page(i)
        blocks = page.get_text("blocks")
        page_lines = []
        for b in blocks:
            # b[4] é o texto do bloco; normaliza espaços e quebras
            text = " ".join(b[4].split())
            if text:
                page_lines.append(text)
        pages_text.append("\n".join(page_lines))
    return "\n".join(pages_text)


FOREX_SYMBOLS = [
    "AUDCAD","AUDCHF","AUDJPY","AUDNOK","AUDNZD","AUDSGD","AUDUSD",
    "CADCHF","CADJPY","CADSGD","CHFJPY","CHFSEK","CHFSGD",
    "EURAUD","EURCAD","EURCHF","EURGBP","EURJPY","EURNOK","EURNZD","EURPLN","EURSEK","EURSGD","EURUSD","EURZAR",
    "GBPAUD","GBPCAD","GBPCHF","GBPJPY","GBPMXN","GBPNOK","GBPNZD","GBPPLN","GBPSEK","GBPSGD","GBPUSD","GBPZAR",
    "NOKJPY","NZDCAD","NZDCHF","NZDJPY","NZDUSD","SGDJPY",
    "USDCAD","USDCHF","USDCNH","USDCZK","USDHUF","USDIDR","USDILS","USDINR","USDJPY","USDKRW","USDMXN","USDNOK","USDPLN","USDSEK","USDSGD","USDTHB","USDTWD","USDZAR","ZARJPY",
]


def parse_forex_from_pdf(text: str) -> List[Instrument]:
    instruments = []
    # Padrão flexível para linhas de forex
    # Grupos: 1=symbol, 2=description, 3=leverage, 4=contract_size, 5=value_per_pip, 6=min_lot, 7=max_lot, 8=financing, 9=open, 10=close, 11=break, 12=tz
    pattern = re.compile(
        r"^(AUDCAD|AUDCHF|AUDJPY|AUDNOK|AUDNZD|AUDSGD|AUDUSD|CADCHF|CADJPY|CADSGD|CHFJPY|CHFSEK|CHFSGD|EURAUD|EURCAD|EURCHF|EURGBP|EURJPY|EURNOK|EURNZD|EURPLN|EURSEK|EURSGD|EURUSD|EURZAR|GBPAUD|GBPCAD|GBPCHF|GBPJPY|GBPMXN|GBPNOK|GBPNZD|GBPPLN|GBPSEK|GBPSGD|GBPUSD|GBPZAR|NOKJPY|NZDCAD|NZDCHF|NZDJPY|NZDUSD|SGDJPY|USDCAD|USDCHF|USDCNH|USDCZK|USDHUF|USDIDR|USDILS|USDINR|USDJPY|USDKRW|USDMXN|USDNOK|USDPLN|USDSEK|USDSGD|USDTHB|USDTWD|USDZAR|ZARJPY)\s+"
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


def parse_bullion_from_pdf(text: str) -> List[Instrument]:
    instruments = []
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


def parse_mini_from_pdf(text: str) -> List[Instrument]:
    instruments = []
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


def parse_crypto_from_pdf(text: str) -> List[Instrument]:
    instruments = []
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


def parse_commodity_cash_from_pdf(text: str) -> List[Instrument]:
    instruments = []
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


def parse_commodity_futures_from_pdf(text: str) -> List[Instrument]:
    instruments = []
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


def parse_index_cash_from_pdf(text: str) -> List[Instrument]:
    instruments = []
    pattern = re.compile(
        r"^(AUS200|CN50|EU50|FRA40|GER40|HK50|IT40|JPN225|NETH25|SGFREE|SPA35|SWI20|UK100|US30|US500|USTECH|USTEC|NAS100|SPX500)\s+"
        r"(.+?)\s+"
        r"([\d.]+%)\s+"
        r"([A-Z]{3}\s+\d+\s*x?\s*[A-Za-z]*)\s+"
        r"([A-Z]{3}\s+[\d.]+\s+per\s+[\d.]+)\s+"
        r"(\d+)\s+"
        r"(\d+)\s+"
        r"(.+?)\s+"
        r"([\d:]+\s+(?:Monday|SGT))\s+"
        r"([\d:]+\s+(?:Friday|CET|Saturday))\s+"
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


def parse_index_futures_from_pdf(text: str) -> List[Instrument]:
    instruments = []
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


def parse_all_from_pdf() -> List[Instrument]:
    text = extract_all_text(PDF_PATH)
    all_instruments = []
    all_instruments.extend(parse_mini_from_pdf(text))
    all_instruments.extend(parse_forex_from_pdf(text))
    all_instruments.extend(parse_bullion_from_pdf(text))
    all_instruments.extend(parse_crypto_from_pdf(text))
    all_instruments.extend(parse_commodity_cash_from_pdf(text))
    all_instruments.extend(parse_commodity_futures_from_pdf(text))
    all_instruments.extend(parse_index_cash_from_pdf(text))
    all_instruments.extend(parse_index_futures_from_pdf(text))
    return all_instruments


def get_all_instruments() -> List[Instrument]:
    """Retorna instrumentos hardcoded + parseados do PDF."""
    parsed = parse_all_from_pdf()
    # Criar um dicionário para deduplicar
    combined: Dict[str, Instrument] = {}
    for inst in HARDCODED_INSTRUMENTS:
        combined[inst.symbol] = inst
    for inst in parsed:
        if inst.symbol not in combined:
            combined[inst.symbol] = inst
    return list(combined.values())


def get_sqx_fields(inst: Instrument) -> dict:
    """Mapeia um Instrumento para os campos do StrategyQuant X 'Add Instrument'."""

    data_type_map = {
        "FOREX": "Forex",
        "MINI_FX": "Forex",
        "BULLION": "CFD",
        "CRYPTO": "CFD",
        "COMMODITY_CASH": "CFD",
        "COMMODITY_FUTURES": "Futures",
        "INDEX_CASH": "CFD",
        "INDEX_FUTURES": "Futures",
        "SHARE_UK": "Stock",
        "SHARE_DUBAI": "Stock",
        "SHARE_EU": "Stock",
    }
    data_type = data_type_map.get(inst.category, "Forex")

    # === Pip/Tick size e step ===
    if inst.category in ("FOREX", "MINI_FX"):
        if "JPY" in inst.symbol:
            pip_tick_size = "0.01"
            pip_tick_step = "0.001"
        else:
            pip_tick_size = "0.0001"
            pip_tick_step = "0.00001"
    elif inst.category == "BULLION":
        if "XAG" in inst.symbol:
            pip_tick_size = "0.1"
            pip_tick_step = "0.01"
        else:
            pip_tick_size = "1.00"
            pip_tick_step = "0.01"
    elif inst.category in ("INDEX_CASH", "INDEX_FUTURES"):
        if "SGFREE" in inst.symbol:
            pip_tick_size = "0.10"
            pip_tick_step = "0.01"
        else:
            pip_tick_size = "1.00"
            pip_tick_step = "1.00"
    elif inst.category == "COMMODITY_CASH":
        pip_tick_size = "0.01"
        pip_tick_step = "0.01"
    elif inst.category == "COMMODITY_FUTURES":
        pip_tick_size = "0.10"
        pip_tick_step = "0.01"
    elif inst.category == "CRYPTO":
        pip_tick_size = "1.00"
        pip_tick_step = "0.01"
    else:
        pip_tick_size = "0.01"
        pip_tick_step = "0.01"

    # === Point value in $ ===
    # IMPORTANTE: O SQX espera o Point Value na moeda de conta (USD).
    # Para forex, o valor do pip é: ContractSize × PipSize na moeda de cotação.
    # Se a conta é USD e a cotação não é USD, é necessário converter.
    # Ref: https://strategyquant.com/forum/topic/3214-how-to-dont-forget-the-point-value/
    #      "you always need to use the current market rate to get the point value in USD"
    point_value = "1"
    if inst.category in ("FOREX", "MINI_FX"):
        contract_units = 10000 if ".min" in inst.symbol else 100000
        quote_ccy = get_quote_currency(inst.value_per_pip)
        point_value = get_fx_point_value(contract_units, quote_ccy)
    elif inst.category == "BULLION":
        if "XAG" in inst.symbol:
            point_value = "5000"    # 5,000 oz (silver) — já em USD no PDF
        else:
            point_value = "100"     # 100 oz (gold/platinum) — já em USD no PDF
    elif inst.category in ("INDEX_CASH", "INDEX_FUTURES"):
        # Extrair o multiplicador do contract size, ex: "USD 20 x Index" → 20
        m = re.search(r"([\d.]+)\s*x\s*[A-Za-z]", inst.contract_size)
        if m:
            point_value = m.group(1)
        else:
            # Fallback: extrair do value_per_pip, ex: "USD 1 per 1.00" → 1
            m2 = re.search(r"([\d.]+)\s+per", inst.value_per_pip)
            if m2:
                point_value = m2.group(1)
    elif inst.category == "COMMODITY_CASH":
        point_value = "10"  # USD 10 Barrels → 10 barrels
    elif inst.category == "COMMODITY_FUTURES":
        # Ex: "1,000 barrels" → 1000; "25,000 lbs" → 25000
        m = re.search(r"([\d,]+)", inst.contract_size)
        if m:
            point_value = m.group(1).replace(",", "")
        else:
            m2 = re.search(r"USD\s+([\d.]+)\s+per", inst.value_per_pip)
            if m2:
                point_value = m2.group(1)

    # === Default spread (estimativas realistas para backtest) ===
    if inst.category in ("FOREX", "MINI_FX"):
        if inst.symbol in ("EURUSD", "GBPUSD", "USDJPY"):
            default_spread = "1.0"
        elif inst.symbol in ("AUDUSD", "USDCAD", "EURGBP", "USDCHF"):
            default_spread = "1.5"
        elif "JPY" in inst.symbol:
            default_spread = "2.0"
        else:
            default_spread = "3.0"
    elif inst.category == "BULLION":
        if "XAU" in inst.symbol:
            default_spread = "35"  # gold spread típico em pips de 2 casas
        else:
            default_spread = "3"
    elif inst.category == "CRYPTO":
        default_spread = "50"
    elif inst.category in ("INDEX_CASH", "INDEX_FUTURES"):
        default_spread = "1.0"
    elif inst.category in ("COMMODITY_CASH", "COMMODITY_FUTURES"):
        default_spread = "5"
    else:
        default_spread = "1"

    # === Default slippage ===
    default_slippage = "1" if inst.category in ("FOREX", "MINI_FX") else "2"

    # === Min distance ===
    min_distance = "0"

    # === Order size ===
    order_size_multiplier = inst.min_trade_size if inst.min_trade_size else "1"
    order_size_step = inst.trade_step_size if inst.trade_step_size else inst.min_trade_size
    if not order_size_step:
        order_size_step = "0.01" if inst.category in ("FOREX", "MINI_FX", "BULLION") else "1"

    # === Commissions ===
    # Standard account = spread only (None)
    # Premium/Elite: USD $4.50 per round-turn standard lot
    commissions_model = "None"

    # === Swap ===
    triple_swap = inst.financing_day if inst.financing_day else "WEDNESDAY"
    rollout_hour = "23:00"

    return {
        "Broker profile": "Axi Select",
        "Instrument": inst.symbol,
        "Data type": data_type,
        "Description": inst.description,
        "Pip/Tick size": pip_tick_size,
        "Pip/Tick step": pip_tick_step,
        "Point value in $": point_value,
        "Default spread * pips": default_spread,
        "Default slippage * pips": default_slippage,
        "Min distance": min_distance,
        "Order size multiplier": order_size_multiplier,
        "Order size step": order_size_step,
        "Default commissions model": commissions_model,
        "Swap Use": "true",
        "Swap type": "money",
        "Swap Long ($/day)": "0",
        "Swap Short ($/day)": "0",
        "Triple swap on": triple_swap,
        "Rollout hour": rollout_hour,
        # Metadados extras
        "_Contract Size": inst.contract_size,
        "_Leverage/Margin": inst.leverage or inst.margin_rate or "N/A",
        "_Value per Pip": inst.value_per_pip,
        "_Quote Currency": get_quote_currency(inst.value_per_pip) if inst.category in ("FOREX", "MINI_FX") else "N/A",
        "_Rate to USD": str(RATES_TO_USD.get(get_quote_currency(inst.value_per_pip), 1.0)) if inst.category in ("FOREX", "MINI_FX") else "N/A",
        "_Max Trade Size": inst.max_trade_size,
        "_Trading Break": inst.trading_break,
        "_Time Zone": inst.time_zone,
    }


def print_sqx_format(fields: dict):
    print("=" * 65)
    print("  STRATEGYQUANT X — ADD INSTRUMENT (Axi Select Profile)")
    print("=" * 65)
    for key, val in fields.items():
        if key.startswith("_"):
            continue
        print(f"  {key:.<38} {val}")
    print("-" * 65)
    print("  METADADOS EXTRA (do PDF Axi Select):")
    for key, val in fields.items():
        if key.startswith("_"):
            print(f"  {key[1:]:.<38} {val}")
    print("=" * 65)
    print()
    print("  INSTRUÇÕES:")
    print("  1. Abre StrategyQuant X → Data → Add Instrument")
    print("  2. Preenche os campos acima exatamente como indicado")
    print("  3. Em 'Broker profile', podes criar um novo: 'Axi Select'")
    print("  4. Para contas Premium/Elite, muda 'Commissions' para 'Per trade'")
    print("  5. Os valores de swap (Long/Short) não constam no PDF;")
    print("     consulta o MT5 da Axi ou deixa em 0 para backtest inicial.")
    print("=" * 65)


def main():
    import argparse
    parser = argparse.ArgumentParser(
        description="Ferramenta Axi Select → StrategyQuant X Add Instrument"
    )
    parser.add_argument("symbol", nargs="?", help="Símbolo a pesquisar (ex: EURUSD, XAUUSD)")
    parser.add_argument("--list", action="store_true", help="Listar todos os símbolos disponíveis")
    parser.add_argument("--json", action="store_true", help="Output em JSON")
    parser.add_argument("--csv", action="store_true", help="Exportar todos os instrumentos para CSV")
    parser.add_argument("--search", action="store_true", help="Pesquisa parcial (case-insensitive)")
    parser.add_argument("--pdf-only", action="store_true", help="Usar apenas dados parseados do PDF")
    args = parser.parse_args()

    if args.pdf_only:
        instruments = parse_all_from_pdf()
    else:
        instruments = get_all_instruments()

    if not instruments:
        print("[AVISO] Nenhum instrumento encontrado.")
        return

    if args.csv:
        import csv
        csv_path = Path("axi_select_sqx_instruments.csv")
        fieldnames = [
            "symbol", "description", "category", "data_type",
            "pip_tick_size", "pip_tick_step", "point_value",
            "default_spread", "default_slippage", "min_distance",
            "order_size_multiplier", "order_size_step", "commissions_model",
            "triple_swap", "rollout_hour", "contract_size", "leverage",
            "value_per_pip", "max_trade_size", "time_zone"
        ]
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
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
                    "max_trade_size": sqx["_Max Trade Size"],
                    "time_zone": sqx["_Time Zone"],
                })
        print(f"CSV exportado: {csv_path.resolve()}")
        print(f"Total de linhas: {len(instruments)}")
        return

    if args.list:
        print(f"{'Símbolo':<18} {'Categoria':<20} {'Descrição'}")
        print("-" * 70)
        for inst in sorted(instruments, key=lambda x: x.symbol):
            print(f"{inst.symbol:<18} {inst.category:<20} {inst.description}")
        print(f"\nTotal: {len(instruments)} instrumentos")
        return

    if not args.symbol:
        parser.print_help()
        return

    query = args.symbol.upper()
    matches = []
    if args.search:
        matches = [i for i in instruments if query in i.symbol.upper() or query in i.description.upper()]
    else:
        matches = [i for i in instruments if i.symbol.upper() == query]

    if not matches:
        matches = [i for i in instruments if query in i.symbol.upper()]

    if not matches:
        print(f"Símbolo '{args.symbol}' não encontrado.")
        print(f"Total disponível: {len(instruments)} instrumentos.")
        print("Tente: --list | --search <termo>")
        return

    results = []
    for inst in matches:
        fields = get_sqx_fields(inst)
        results.append({"symbol": inst.symbol, "sqx_fields": fields})

    if args.json:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        for r in results:
            print_sqx_format(r["sqx_fields"])


if __name__ == "__main__":
    main()
