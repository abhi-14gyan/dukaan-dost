"""Rules and simulated understanding for Dukaan Dost.

No screen code lives here. All rules are in the RULES object, with a version and
source, so they can be changed or audited without touching the interface.

Student concept. Not an official FSSAI product. Demo data.
"""
from __future__ import annotations

import re
import unicodedata
from copy import deepcopy
from dataclasses import dataclass, field
from typing import Optional

# --------------------------------------------------------------------------
# Rules (PRD section 7: retail shop that only sells food)
# --------------------------------------------------------------------------
INF = float("inf")

RULES = {
    "version": "2026-12-22 student demo",
    "checked_on": "22 Dec 2026",
    "scope": "Retail shop that only sells food",
    "source": {
        "thresholds": "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2239834",
        "fees": "https://foscos.fssai.gov.in/assets/docs/Revised_2ndApril2026KindofBusinessEligibility.pdf",
        "suspension": "https://fssai.gov.in/docs/whatsnew/gazette/69b2a2c804123Notification%20dt%2010.03.2026.pdf",
        "no_renewal": "https://fssai.gov.in/upload/advisories/2026/03/69c6a23234827order_27032026.pdf",
    },
    "tiers": [
        {"id": "basic", "max_inclusive": 15_000_000, "fee": 100,
         "name": {"en": "Basic Registration", "hi": "बेसिक रजिस्ट्रेशन"}},
        {"id": "state", "max_inclusive": 500_000_000, "fee": 5000,
         "name": {"en": "State licence", "hi": "राज्य लाइसेंस"}},
        {"id": "central", "max_inclusive": INF, "fee": 7500,
         "name": {"en": "Central licence", "hi": "केंद्रीय लाइसेंस"}},
    ],
    "suspension": ("Annual fee not paid on time: registration or licence is deemed suspended, "
                   "and no food business is allowed until it is revoked on payment."),
}

# --------------------------------------------------------------------------
# Simulated understanding: simple keyword rules (PRD section 8)
# --------------------------------------------------------------------------
def _nf(s: str) -> str:
    return unicodedata.normalize("NFC", s)


def _words(*items: str) -> frozenset:
    return frozenset(_nf(i) for i in items)


KW = {
    "shop": _words("kirana", "grocery", "shop", "shops", "dukaan", "दुकान", "किराना"),
    "make": _words("fry", "fries", "fried", "frying", "cook", "cooks", "cooked", "cooking", "sweets",
                   "sweet", "mithai", "samosa", "samosas", "talti", "talte", "talta", "banate",
                   "banata", "banati", "chakki", "तलती", "तलते", "तलता", "मिठाई", "बनाते", "बनाता", "बनाती"),
    "neg": _words("no", "not", "nahi", "nahin", "nhi", "never", "dont", "doesnt", "without", "नहीं", "नही"),
    "only": _words("only", "just", "sirf", "सिर्फ", "सिर्फ़"),
    "sell_verb": _words("sell", "sells", "selling", "bechte", "bechta", "बेचते", "बेचता"),
    # "snacks" is read as packaged snacks: the deliberate demo misread (PRD section 9)
    "sell_only_word": _words("packed", "snack", "snacks"),
    "online": _words("online", "swiggy", "zomato", "amazon", "flipkart"),
    "hai": _words("hai", "hain", "है", "हैं"),
    "lic": _words("licence", "license", "registration", "लाइसेंस", "रजिस्ट्रेशन"),
    "fee": _words("fee", "fees", "phees", "फीस", "फ़ीस"),
    "paid": _words("bhari", "bhara", "paid", "भरी", "भरा"),
    "lakh": _words("lakh", "lakhs", "lac", "lacs", "लाख"),
    "crore": _words("crore", "crores", "cr", "करोड़", "करोड", "करोड़ों"),
    "rupee": _words("rs", "inr", "rupees", "rupee", "rupaye", "rupaya", "रुपये", "रुपए", "रूपये", "रुपया"),
    "day": _words("roz", "rozana", "daily", "day", "din", "रोज", "रोज़", "रोजाना", "दिन"),
    "month": _words("mahina", "mahine", "mahinah", "month", "monthly", "महीना", "महीने", "मासिक"),
    "year": _words("year", "yearly", "annual", "annually", "saal", "sal", "yr", "साल", "सालाना"),
}
FREQ_MULT = {"year": 1, "month": 12, "day": 365}

_DEVANAGARI_DIGITS = str.maketrans("०१२३४५६७८९", "0123456789")
# Word characters plus the Devanagari block (vowel signs are not \w), minus the danda marks.
_TOKEN = re.compile(r"[\w\u0900-\u0963\u0966-\u097F]+(?:\.\d+)?", re.UNICODE)
_NUMBER = re.compile(r"^\d+(\.\d+)?$")


def norm(text: str) -> str:
    s = _nf(str(text or "")).lower().translate(_DEVANAGARI_DIGITS)
    s = s.replace("₹", " rs ")
    s = re.sub(r"(?<=\d),(?=\d)", "", s)          # 1,50,000 -> 150000
    s = s.replace("'", "").replace("’", "")
    return _nf(s)


def tokenize(text: str) -> list[str]:
    return _TOKEN.findall(text)


@dataclass
class Facts:
    retail: Optional[bool] = None
    makes_food: Optional[bool] = None
    imports: Optional[bool] = None
    online: Optional[bool] = None
    turnover: Optional[int] = None          # rupees per year
    estimated: bool = False                 # derived from daily or monthly sales
    freq: Optional[str] = None
    raw_amount: Optional[int] = None
    multi_amount: bool = False
    registered: Optional[bool] = None
    fee_paid: Optional[bool] = None
    band: Optional[str] = None              # owner picked a yearly band
    estimate_confirmed: bool = False
    flagged: bool = False                   # owner said it is wrong or asked for a person

    def copy(self) -> "Facts":
        return deepcopy(self)


def parse(raw: str) -> Facts:
    """Extract facts from free text. Unknown stays None. Never guess."""
    tk = tokenize(norm(raw))
    f = Facts()
    n = len(tk)

    def tok(i: int) -> str:
        return tk[i] if 0 <= i < n else ""

    def is_neg(w: str) -> bool:
        return w in KW["neg"]

    def neg_before(i: int, k: int) -> bool:
        return any(is_neg(tk[j]) for j in range(max(0, i - k), i))

    def neg_after(i: int, k: int) -> bool:
        return any(is_neg(tk[j]) for j in range(i + 1, min(n - 1, i + k) + 1))

    if any(w in KW["shop"] for w in tk):
        f.retail = True

    made_pos = made_neg = sell_only = False
    for i, w in enumerate(tk):
        if w in KW["make"]:
            if neg_before(i, 3) or neg_after(i, 2):
                made_neg = True
            else:
                made_pos = True
        if w in KW["sell_only_word"]:
            sell_only = True
        if w in KW["only"] and tok(i + 1) in KW["sell_verb"]:
            sell_only = True
    f.makes_food = True if made_pos else (False if (made_neg or sell_only) else None)

    def flag(pred) -> Optional[bool]:
        pos = neg = False
        for i, w in enumerate(tk):
            if pred(w):
                if neg_before(i, 2) or neg_after(i, 1):
                    neg = True
                else:
                    pos = True
        return True if pos else (False if neg else None)

    f.online = flag(lambda w: w in KW["online"])
    f.imports = flag(lambda w: w.startswith("import") or w.startswith(_nf("विदेश")))

    reg: Optional[bool] = None
    for i, w in enumerate(tk):
        if w in ("registered", "unregistered"):
            negated = (w == "unregistered" or neg_before(i, 2) or is_neg(tok(i + 1))
                       or (tok(i + 1) in KW["hai"] and is_neg(tok(i + 2))))
            if negated:
                reg = False
            elif reg is not False:
                reg = True
        if w in KW["lic"]:
            a, b = tok(i + 1), tok(i + 2)
            if is_neg(a) and b in KW["hai"]:
                reg = False
            elif a in KW["hai"] and reg is not False:
                reg = True
    f.registered = reg

    paid: Optional[bool] = None
    for i, w in enumerate(tk):
        if w == "unpaid":
            paid = False
            continue
        if w in KW["paid"]:
            negated = neg_before(i, 2) or neg_after(i, 1)
            fee_near = any(x in KW["fee"] for x in tk[max(0, i - 4): i + 3])
            if negated and (fee_near or w == "paid"):
                paid = False
            elif fee_near and paid is not False:
                paid = True
    f.fee_paid = paid

    def freq_at(idxs):
        for j in idxs:
            x = tok(j)
            if x in KW["day"]:
                return "day"
            if x in KW["month"]:
                return "month"
            if x in KW["year"]:
                return "year"
        return None

    cands = []
    for i, w in enumerate(tk):
        if not _NUMBER.match(w):
            continue
        val = float(w)
        nx, pv = tok(i + 1), tok(i - 1)
        amount, used = None, 1
        if nx in KW["lakh"]:
            amount, used = round(val * 1e5), 2
        elif nx in KW["crore"]:
            amount, used = round(val * 1e7), 2
        elif nx in KW["rupee"] or pv in KW["rupee"]:
            amount = round(val)
        freq = freq_at([i + used, i + used + 1, i + used + 2, i - 1, i - 2])
        if amount is None:
            if not freq:                     # a bare number counts only next to roz / monthly / yearly words
                continue
            amount = round(val)
        cands.append((amount, freq or "year"))

    if cands:
        yearly = {a * FREQ_MULT[fr] for a, fr in cands}
        if len(yearly) == 1:
            a, fr = cands[0]
            f.raw_amount, f.freq = a, fr
            f.turnover = a * FREQ_MULT[fr]
            f.estimated = fr != "year"
        else:
            f.multi_amount = True            # more than one different amount: ask, never guess
    return f


# --------------------------------------------------------------------------
# Decision order (PRD section 7)
# --------------------------------------------------------------------------
def tier_for(f: Facts) -> Optional[dict]:
    if f.band:
        return next(t for t in RULES["tiers"] if t["id"] == f.band)
    if f.turnover is None:
        return None
    return next(t for t in RULES["tiers"] if f.turnover <= t["max_inclusive"])


@dataclass
class Decision:
    status: str                                   # "handoff" | "ask" | "result"
    reason: Optional[str] = None
    missing: list = field(default_factory=list)
    tier: Optional[dict] = None
    fee: Optional[int] = None
    warn: Optional[str] = None                    # "suspended" | "check-fee"


def decide(f: Facts) -> Decision:
    if f.flagged:
        return Decision("handoff", reason="flagged")
    if f.retail is False:                                   # 1. not a food retail shop
        return Decision("handoff", reason="not-retail")
    if f.makes_food is True:                                # 2. makes or cooks food
        return Decision("handoff", reason="makes-food")
    if f.imports is True:
        return Decision("handoff", reason="imports")
    if f.online is True:
        return Decision("handoff", reason="online")
    missing = []
    if f.retail is None:
        missing.append("retail")
    if f.makes_food is None:                                # 3. not clear whether food is made
        missing.append("makes_food")
    if not f.band and f.turnover is None:                   # 4. turnover missing
        missing.append("turnover")
    elif not f.band and f.estimated and not f.estimate_confirmed:
        missing.append("estimate")
    if f.fee_paid is False and f.registered is None:
        missing.append("registered")
    if missing:
        return Decision("ask", missing=missing)
    tier = tier_for(f)                                      # 5. apply the table
    warn = None
    if f.registered is True and f.fee_paid is False:        # 6. suspension warning first
        warn = "suspended"
    elif f.registered is True and f.fee_paid is None:       # 7. fee status unknown
        warn = "check-fee"
    return Decision("result", tier=tier, fee=tier["fee"], warn=warn)


# --------------------------------------------------------------------------
# Display helpers
# --------------------------------------------------------------------------
def inr(n: int) -> str:
    """Indian digit grouping: 1095000 -> 10,95,000."""
    s = str(int(n))
    if len(s) <= 3:
        return s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2:
        parts.insert(0, head[-2:])
        head = head[:-2]
    if head:
        parts.insert(0, head)
    return ",".join(parts + [tail])


def human(n: int, lang: str, words: dict) -> str:
    def fx(x):
        return f"{x:.2f}".rstrip("0").rstrip(".")
    if n >= 1e7:
        return f"₹{fx(n / 1e7)} {words['crore']}"
    if n >= 1e5:
        return f"₹{fx(n / 1e5)} {words['lakh']}"
    return f"₹{inr(n)}"
