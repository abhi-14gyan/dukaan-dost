"""PRD section 11 tests, plus extra checks on the keyword rules."""
import pytest

from engine import decide, parse


def outcome(text, **edit):
    f = parse(text)
    for k, v in edit.items():
        setattr(f, k, v)
    return f, decide(f)


def tier(d):
    return d.status, d.tier["name"]["en"], d.fee


# ---- section 11 -----------------------------------------------------------
def test_1_grocery_8_lakh_packed():
    _, d = outcome("Grocery, 8 lakh, only packed goods")
    assert tier(d) == ("result", "Basic Registration", 100)


@pytest.mark.parametrize("text,name,fee", [
    ("Grocery, 1.5 crore", "Basic Registration", 100),
    ("Grocery, 2 crore", "State licence", 5000),
    ("Grocery, 60 crore", "Central licence", 7500),
])
def test_2_to_4_after_owner_says_only_sells(text, name, fee):
    # Rule 3: "grocery" alone does not say whether food is made, so the app asks first.
    _, d = outcome(text)
    assert d.status == "ask" and d.missing == ["makes_food"]
    _, d = outcome(text, makes_food=False)
    assert tier(d) == ("result", name, fee)


def test_5_also_fries_snacks_is_handoff_with_no_fee():
    _, d = outcome("Grocery, also fries snacks")
    assert d.status == "handoff" and d.fee is None


def test_6_kirana_no_amount_asks_turnover():
    _, d = outcome("Kirana shop")
    assert d.status == "ask" and "turnover" in d.missing


def test_7_roz_3000_shows_yearly_estimate_and_asks_to_confirm():
    f, d = outcome("Roz 3000 ki bikri")
    assert f.turnover == 3000 * 365 and f.estimated
    assert d.status == "ask" and "estimate" in d.missing
    _, d = outcome("Roz 3000 ki bikri", retail=True, makes_food=False, estimate_confirmed=True)
    assert tier(d) == ("result", "Basic Registration", 100)


def test_8_registered_fee_unpaid_shows_suspension_first():
    f, _ = outcome("Registered, fee nahi bhari")
    assert f.registered is True and f.fee_paid is False
    _, d = outcome("Registered, fee nahi bhari", retail=True, makes_food=False, band="basic")
    assert d.status == "result" and d.warn == "suspended"


# ---- boundaries ------------------------------------------------------------
@pytest.mark.parametrize("text,name", [
    ("Grocery, only packed goods, 1.5 crore", "Basic Registration"),
    ("Grocery, only packed goods, 1.51 crore", "State licence"),
    ("Grocery, only packed goods, 50 crore", "State licence"),
    ("Grocery, only packed goods, 50.5 crore", "Central licence"),
    ("Grocery, only packed goods, ₹1,50,00,000 a year", "Basic Registration"),
])
def test_threshold_edges(text, name):
    _, d = outcome(text)
    assert d.tier["name"]["en"] == name


# ---- keyword rules ---------------------------------------------------------
def test_recovery_chip_is_deliberately_misread_as_only_sells():
    f, d = outcome("Kirana and snacks shop, about 8 lakh a year.")
    assert f.makes_food is False and d.status == "result" and d.fee == 100


@pytest.mark.parametrize("text,expected", [
    ("Grocery, we do not cook, 10 lakh", False),
    ("kirana dukaan mithai nahi banate, 5 lakh saal", False),
    ("किराना दुकान, मिठाई नहीं बनाते, 2 करोड़ सालाना", False),
    ("किराना दुकान, समोसा तलते हैं, 60 लाख", True),
    ("Kirana shop", None),
])
def test_making_food_and_negation(text, expected):
    assert parse(text).makes_food is expected


def test_hindi_amounts():
    assert parse("किराना दुकान, सिर्फ बेचते हैं, 8 लाख").turnover == 800_000
    assert parse("किराना दुकान, 2 करोड़ सालाना").turnover == 20_000_000


def test_monthly_is_an_estimate():
    f = parse("Grocery shop only sells, 5 lakh per month")
    assert f.turnover == 6_000_000 and f.estimated and f.freq == "month"


def test_two_different_amounts_are_never_guessed():
    f = parse("Kirana, packed goods only, 2 lakh and 5 lakh")
    assert f.turnover is None and f.multi_amount


def test_online_and_import_go_to_a_person():
    assert decide(parse("Kirana, packed, 8 lakh, Swiggy par bhi bechte")).reason == "online"
    assert decide(parse("Kirana, packed, 8 lakh, import karte hain")).reason == "imports"


def test_registration_and_fee_phrases():
    f = parse("Kirana, packed, 8 lakh, licence hai, fees paid")
    assert (f.registered, f.fee_paid) == (True, True)
    f = parse("किराना, packed, 8 लाख, रजिस्ट्रेशन है, फीस नहीं भरी")
    assert (f.registered, f.fee_paid) == (True, False)
    assert parse("Kirana, packed, 8 lakh, not registered").registered is False
    _, d = outcome("Kirana, packed, 8 lakh, registered")
    assert d.warn == "check-fee"


def test_unknown_stays_none():
    f = parse("hello")
    assert (f.retail, f.makes_food, f.turnover, f.registered, f.fee_paid, f.online, f.imports) == (None,) * 7

