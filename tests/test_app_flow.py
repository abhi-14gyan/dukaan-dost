"""Drives the real Streamlit script headlessly: the recovery demo by taps only."""
from pathlib import Path

from streamlit.testing.v1 import AppTest


def text_of(at):
    out = []
    for e in at.get("html"):
        out.append(e.value)
    return " ".join(out)


def new_app():
    at = AppTest.from_file(str(Path(__file__).resolve().parent.parent / "app.py"), default_timeout=30)
    at.run()
    assert not at.exception, at.exception
    return at


def btn(at, key):
    return next(b for b in at.button if b.key == key)


def test_recovery_demo_by_taps_only():
    at = new_app()
    btn(at, "btn_scan").click().run()
    assert at.session_state.screen == "language"            # language is asked first
    btn(at, "btn_lang_en").click().run()
    assert at.session_state.screen == "start" and at.session_state.lang == "en"

    btn(at, "chip_0").click().run()
    at.checkbox(key="consent_box").check().run()
    assert btn(at, "btn_check").disabled is False
    btn(at, "btn_check").click().run()
    assert at.session_state.screen == "confirm"
    assert at.session_state.facts.makes_food is False         # the deliberate misread

    btn(at, "btn_confirm").click().run()
    assert at.session_state.screen == "answer"
    html = text_of(at)
    assert "Basic Registration" in html and "Checked on 22 Dec 2026" in html
    assert "Student concept. Not an official FSSAI product. Demo data." in html

    btn(at, "btn_wrong").click().run()
    at.checkbox(key="w_fry").check().run()
    btn(at, "btn_send_wrong").click().run()
    assert at.session_state.screen == "handoff"
    html = text_of(at)
    assert "Do not pay anything yet" in html and "Basic Registration" not in html
    assert "DEMO-0003" in html and "Target reply: 2 working days (proposed)." in html

    btn(at, "btn_to_help").click().run()
    assert at.session_state.screen == "helpdesk"
    html = text_of(at)
    assert "DEMO-0003" in html and "Mark resolved" in " ".join(b.label for b in at.button)
    btn(at, "res_DEMO-0003").click().run()
    assert next(c for c in at.session_state.cases if c["id"] == "DEMO-0003")["status"] == "resolved"


def test_estimate_must_be_confirmed():
    at = new_app()
    btn(at, "btn_scan").click().run()
    btn(at, "btn_lang_en").click().run()
    at.text_area(key="story").set_value("Kirana, roz 3000 ki bikri").run()
    btn(at, "btn_use_words").click().run()
    at.checkbox(key="consent_box").check().run()
    btn(at, "btn_check").click().run()
    assert btn(at, "btn_confirm").disabled is True
    assert "₹30" in text_of(at) or "10,95,000" in text_of(at)
    run = at.session_state.run
    at.session_state.facts.makes_food = False
    btn(at, f"est_yes_{run}").click().run()
    assert btn(at, "btn_confirm").disabled is False


def test_hindi_result_sentence():
    at = new_app()
    btn(at, "btn_scan").click().run()
    btn(at, "btn_lang_hi").click().run()
    assert at.session_state.lang == "hi"
    btn(at, "chip_1").click().run()
    at.checkbox(key="consent_box").check().run()
    btn(at, "btn_check").click().run()
    btn(at, "btn_confirm").click().run()
    html = text_of(at)
    assert "आपको राज्य लाइसेंस चाहिए। फ़ीस ₹5,000 हर साल है।" in html


OPTS = {
    "shop": ["shop", "other"], "makes": ["no", "yes"], "ext": ["no", "online", "import", "both"],
    "sales": ["s_lt10l", "s_10_50l", "s_50l_15c", "s_15c_50c", "s_gt50c", "daily", "unsure"],
    "daily": [1000, 2000, 3000, 5000, 10000, 25000, 50000, 100000], "reg": ["yes", "no"], "fee": ["yes", "no"],
}


def pick(at, name, value):
    at.selectbox(key=f"a_{name}_{at.session_state.aver}").select_index(OPTS[name].index(value)).run()


def test_language_screen_sets_language_and_moves_on():
    at = new_app()
    btn(at, "btn_scan").click().run()
    btn(at, "btn_lang_hi").click().run()
    assert at.session_state.lang == "hi" and at.session_state.screen == "start"


def test_dropdown_answers_without_typing():
    at = new_app()
    btn(at, "btn_scan").click().run()
    btn(at, "btn_lang_en").click().run()
    assert btn(at, "btn_check").disabled is True
    pick(at, "shop", "shop")
    pick(at, "makes", "no")
    pick(at, "ext", "no")
    pick(at, "sales", "s_15c_50c")
    at.checkbox(key="consent_box").check().run()
    assert btn(at, "btn_check").disabled is False
    btn(at, "btn_check").click().run()
    assert at.session_state.screen == "confirm"
    btn(at, "btn_confirm").click().run()
    html = text_of(at)
    assert "State licence" in html and "5,000" in html


def test_dropdown_food_maker_goes_to_a_person():
    at = new_app()
    btn(at, "btn_scan").click().run()
    btn(at, "btn_lang_en").click().run()
    pick(at, "shop", "shop")
    pick(at, "makes", "yes")
    at.checkbox(key="consent_box").check().run()
    btn(at, "btn_check").click().run()
    btn(at, "btn_confirm").click().run()
    assert at.session_state.screen == "handoff"


def test_daily_sales_must_be_confirmed():
    at = new_app()
    btn(at, "btn_scan").click().run()
    btn(at, "btn_lang_en").click().run()
    pick(at, "shop", "shop")
    pick(at, "makes", "no")
    pick(at, "sales", "daily")
    pick(at, "daily", 3000)
    at.checkbox(key="consent_box").check().run()
    btn(at, "btn_check").click().run()
    assert at.session_state.facts.turnover == 3000 * 365 and at.session_state.facts.estimated
    assert btn(at, "btn_confirm").disabled is True


def test_voice_text_fills_the_dropdowns():
    at = new_app()
    btn(at, "btn_scan").click().run()
    btn(at, "btn_lang_en").click().run()
    at.text_input(key="voice_in").set_value("Kirana dukaan, only packed goods, 3 lakh a year, registered, fee nahi bhari.").run()
    a = at.session_state.ans
    assert a["shop"] == "shop" and a["makes"] == "no" and a["sales"] == "said" and a["reg"] == "yes" and a["fee"] == "no"
    assert at.selectbox(key=f"a_shop_{at.session_state.aver}").value == "Kirana or grocery shop"
    assert at.selectbox(key=f"a_sales_{at.session_state.aver}").value.startswith("As you said:")
    assert at.text_input(key="voice_in").value == ""        # ready for the next sentence
