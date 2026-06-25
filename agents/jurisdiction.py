EXCHANGE_MAP = {
    ".T": "JP",   # Tokyo Stock Exchange
    ".KS": "KR",  # Korea Exchange
    ".KQ": "KR",
    ".HK": "HK",  # Hong Kong Exchange
    ".L": "UK",   # London Stock Exchange
    ".F": "DE",   # Frankfurt
    ".SI": "SG",  # Singapore Exchange
    ".SS": "CN",  # Shanghai Stock Exchange
    ".SZ": "CN",  # Shenzhen Stock Exchange
    ".SH": "CN",  # Shanghai Stock Exchange
    ".B": "IN",   # Bombay Stock Exchange
    ".NS": "IN",   # National Stock Exchange of India
}

def infer_jurisdiction(company: str, ticker: str | None = None) -> str:
    """
    Infer jurisdiction from ticker suffix or fall back to US/GLOBAL.
    """
    if ticker:
        for suffix, region in EXCHANGE_MAP.items():
            if ticker.endswith(suffix):
                return region

        # Plain alphabetic ticker → assume US
        if ticker.isalpha():
            return "US"

    # No ticker or no match → global fallback
    return "GLOBAL"
