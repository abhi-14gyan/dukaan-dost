"""Dukaan Dost: prototype website (Streamlit).

Student concept. Not an official FSSAI product. Demo data.
Run:  streamlit run app.py
"""
from __future__ import annotations

import html as _html
import json

import streamlit as st

from engine import RULES, Facts, decide, human, inr, parse
from i18n import CHIPS, T, tl
from styles import BLOBS, STRIP, build_css, shopfront_html

st.set_page_config(page_title="Dukaan Dost", page_icon="🏪", layout="centered", initial_sidebar_state="collapsed")

S = st.session_state
SCREENS = ["poster", "language", "start", "confirm", "answer", "handoff", "helpdesk", "coming-later"]


# --------------------------------------------------------------------------
# helpers
# --------------------------------------------------------------------------
def esc(x) -> str:
    return _html.escape(str(x if x is not None else ""))


def H(markup: str) -> None:
    """Render raw HTML. Lines are joined so Markdown never treats indentation as code."""
    st.html("".join(line.strip() for line in markup.strip().splitlines()))


def t(key: str, **kw) -> str:
    return tl(S.lang, key, **kw)


# --------------------------------------------------------------------------
# state
# --------------------------------------------------------------------------
def seed_cases() -> list[dict]:
    def mk(cid, said, status):
        f = parse(said)
        d = decide(f)
        return {"id": cid, "said": said, "facts": f, "reason": d.reason or "asked-person", "extra": "", "status": status}
    return [
        mk("DEMO-0002", "Grocery shop, online bhi bechte hain, Swiggy par. 5 crore a year.", "open"),
        mk("DEMO-0001", "Mere dukaan mein samosa aur mithai banate hain, saal ka 20 lakh.", "resolved"),
    ]


def init_state() -> None:
    if "ready" in S:
        return
    S.ready = True
    S.lang = "en"
    S.screen = "poster"
    S.text = ""
    S.facts = None
    S.run = 0
    S.change_turnover = False
    S.wrong_open = False
    S.wrong_err = False
    S.show_summary = False
    S.case = None
    S.next_case = 3
    S.cases = seed_cases()
    S.scroll = False
    S.ans = {}
    S.aver = 0
    S.parsed = None
    S.heard = ""
    S.heard_ans = None
    S.text_en = ""
    q = st.query_params.get("screen")
    if q in ("helpdesk", "coming-later", "start", "language"):
        S.screen = q


init_state()


def go(screen: str) -> None:
    S.screen = screen
    S.change_turnover = False
    S.scroll = True


def guard() -> str:
    s = S.screen
    if s == "confirm" and S.facts is None:
        return "start"
    if s == "answer":
        if S.facts is None:
            return "start"
        d = decide(S.facts)
        if d.status == "result":
            return "answer"
        return "handoff" if (d.status == "handoff" and S.case) else "confirm"
    if s == "handoff" and not S.case:
        return "start"
    return s


# --------------------------------------------------------------------------
# callbacks
# --------------------------------------------------------------------------
def on_lang() -> None:
    v = S.get("lang_ctl")
    if v:
        S.lang = "hi" if v == "हिंदी" else "en"
    else:                                       # segmented controls can be un-picked: keep the current language
        S["lang_ctl"] = "हिंदी" if S.lang == "hi" else "English"


ANS_NAMES = ("shop", "makes", "ext", "sales", "daily", "reg", "fee")
BAND_OF = {"s_lt10l": "basic", "s_10_50l": "basic", "s_50l_15c": "basic", "s_15c_50c": "state", "s_gt50c": "central"}
DAILY_AMOUNTS = (1000, 2000, 3000, 5000, 10000, 25000, 50000, 100000)


def wkey(name: str) -> str:
    return f"a_{name}_{S.aver}"


def options_for(name: str) -> list:
    if name == "sales":
        said = ["said"] if S.parsed is not None and S.parsed.turnover is not None else []
        return said + ["s_lt10l", "s_10_50l", "s_50l_15c", "s_15c_50c", "s_gt50c", "daily", "unsure"]
    return {"shop": ["shop", "other"], "makes": ["no", "yes"], "ext": ["no", "online", "import", "both"],
            "daily": list(DAILY_AMOUNTS), "reg": ["yes", "no"], "fee": ["yes", "no"]}[name]


def cur(name: str):
    """Current answer id: from the live widget (it holds the shown label) if it exists, else the stored one."""
    k = wkey(name)
    label = S[k] if k in S else None
    if label is not None:
        for oid in options_for(name):
            if opt_label(name, oid, S.lang) == label:
                return oid
    return S.ans.get(name)


def sync_ans() -> None:
    for n in ANS_NAMES:
        v = cur(n)
        if v is None:
            S.ans.pop(n, None)
        else:
            S.ans[n] = v


def facts_to_answers(f: Facts) -> dict:
    a: dict = {}
    if f.retail is not None:
        a["shop"] = "shop" if f.retail else "other"
    if f.makes_food is not None:
        a["makes"] = "yes" if f.makes_food else "no"
    if f.online and f.imports:
        a["ext"] = "both"
    elif f.online:
        a["ext"] = "online"
    elif f.imports:
        a["ext"] = "import"
    elif f.online is False or f.imports is False:
        a["ext"] = "no"
    if f.band:
        a["sales"] = {"basic": "s_50l_15c", "state": "s_15c_50c", "central": "s_gt50c"}[f.band]
    elif f.turnover is not None:
        a["sales"] = "said"
    if f.registered is not None:
        a["reg"] = "yes" if f.registered else "no"
    if f.fee_paid is not None:
        a["fee"] = "yes" if f.fee_paid else "no"
    return a


def answers_to_facts(a: dict, parsed: Facts | None) -> Facts:
    f = Facts()
    if a.get("shop"):
        f.retail = a["shop"] == "shop"
    if a.get("makes"):
        f.makes_food = a["makes"] == "yes"
    ext = a.get("ext")
    if ext:
        f.online = ext in ("online", "both")
        f.imports = ext in ("import", "both")
    sales = a.get("sales")
    if sales in BAND_OF:
        f.band = BAND_OF[sales]
    elif sales == "daily" and a.get("daily"):
        n = int(a["daily"])
        f.raw_amount, f.freq, f.turnover, f.estimated = n, "day", n * 365, True
    elif sales == "said" and parsed is not None:
        f.turnover, f.estimated, f.freq, f.raw_amount = parsed.turnover, parsed.estimated, parsed.freq, parsed.raw_amount
        f.band, f.multi_amount = parsed.band, parsed.multi_amount
    if a.get("reg"):
        f.registered = a["reg"] == "yes"
    if a.get("fee") and a.get("reg") != "no":
        f.fee_paid = a["fee"] == "yes"
    return f


def opt_label(name: str, v, lang: str) -> str:
    if name == "sales" and v == "said":
        return tl(lang, "o_said", x=turnover_text(S.parsed, lang)) if S.parsed is not None else ""
    if name == "daily":
        return tl(lang, "o_daily_n", n=inr(v))
    if name in ("reg", "fee"):
        return tl(lang, "yes" if v == "yes" else "no")
    return tl(lang, {"makes": "o_make_", "ext": "o_ext_"}.get(name, "o_") + v)


def compose_text(a: dict, lang: str) -> str:
    parts = []
    for n in ("shop", "makes", "ext", "sales"):
        v = a.get(n)
        if v:
            parts.append(opt_label(n, v, lang))
    if a.get("sales") == "daily" and a.get("daily"):
        parts.append(opt_label("daily", a["daily"], lang))
    if a.get("reg"):
        parts.append(f"{tl(lang, 'q_registered')} {opt_label('reg', a['reg'], lang)}")
        if a.get("fee") and a["reg"] == "yes":
            parts.append(f"{tl(lang, 'q_fee')} {opt_label('fee', a['fee'], lang)}")
    return "; ".join(parts) + ("." if parts else "")


def apply_text(txt: str) -> None:
    """Typed, example or spoken words fill the answer dropdowns. Nothing is guessed."""
    txt = (txt or "").strip()
    if not txt:
        return
    S.parsed = parse(txt)
    S.ans = facts_to_answers(S.parsed)
    S.aver += 1
    S.heard = txt
    S.heard_ans = dict(S.ans)


def on_voice() -> None:
    txt = S.get("voice_in", "")
    S["voice_in"] = ""
    apply_text(txt)


def pick_chip(i: int) -> None:
    S["story"] = CHIPS[i]
    apply_text(CHIPS[i])


def use_words() -> None:
    apply_text(S.get("story", ""))


def pick_lang(lang: str) -> None:
    S.lang = lang
    S["lang_ctl"] = "हिंदी" if lang == "hi" else "English"
    go("start")


def do_check() -> None:
    sync_ans()
    S.facts = answers_to_facts(S.ans, S.parsed)
    same = bool(S.heard) and S.ans == S.heard_ans
    S.text = S.heard if same else compose_text(S.ans, S.lang)
    S.text_en = S.heard if same else compose_text(S.ans, "en")
    S.case = None
    S.wrong_open = S.show_summary = S.wrong_err = False
    S.run += 1
    go("confirm")


def set_fact(attr: str, key: str) -> None:
    v = S.get(key)
    setattr(S.facts, attr, {"true": True, "false": False}.get(v))


def set_toggle(attr: str, key: str) -> None:
    setattr(S.facts, attr, True if S.get(key) else None)


def pick_band(b: str) -> None:
    S.facts.band = b
    S.facts.estimate_confirmed = True
    S.change_turnover = False


def estimate_yes() -> None:
    S.facts.estimate_confirmed = True


def start_change_turnover() -> None:
    S.change_turnover = True


def create_case(reason: str, extra: str = "") -> None:
    c = {"id": f"DEMO-{S.next_case:04d}", "said": S.text_en or S.text, "facts": S.facts.copy(), "reason": reason, "extra": extra, "status": "open"}
    S.next_case += 1
    S.cases.insert(0, c)
    S.case = c


def do_confirm() -> None:
    d = decide(S.facts)
    if d.status == "handoff":
        create_case(d.reason)
        go("handoff")
    elif d.status == "result":
        go("answer")


def toggle_wrong() -> None:
    S.wrong_open = not S.wrong_open
    S.wrong_err = False


def send_wrong() -> None:
    w = {k: bool(S.get(f"w_{k}")) for k in ("fry", "cook", "online", "other")}
    if not any(w.values()):
        S.wrong_err = True
        return
    if w["fry"] or w["cook"]:
        S.facts.makes_food = True
    if w["online"]:
        S.facts.online = True
    S.facts.flagged = True
    names = [n for k, n in (("fry", "also fries snacks"), ("cook", "also makes or cooks other food"),
                            ("online", "sells online or imports"), ("other", "something else")) if w[k]]
    create_case("owner-correction", ", ".join(names))
    S.wrong_open = False
    go("handoff")


def ask_person() -> None:
    S.facts.flagged = True
    create_case("asked-person")
    go("handoff")


def toggle_summary() -> None:
    S.show_summary = not S.show_summary


def resolve(cid: str) -> None:
    for c in S.cases:
        if c["id"] == cid:
            c["status"] = "resolved"


def restart() -> None:
    S.facts = None
    S.case = None
    S.text = S.text_en = ""
    S.ans, S.parsed, S.heard, S.heard_ans = {}, None, "", None
    S.aver += 1
    S["story"] = ""
    S["consent_box"] = False
    S.wrong_open = S.show_summary = False
    go("start")


# --------------------------------------------------------------------------
# display helpers
# --------------------------------------------------------------------------
def turnover_text(f: Facts, lang: str) -> str:
    if f.band:
        return tl(lang, f"band_{f.band}")
    if f.turnover is None:
        return tl(lang, "v_notsaid")
    base = f"{human(f.turnover, lang, T[lang])} {tl(lang, 'per_year')}"
    return f"{base} ({tl(lang, 'v_estimate')})" if f.estimated else base


def describe(f: Facts, lang: str) -> list[tuple[str, str, str]]:
    def yn(v):
        return (tl(lang, "v_yes"), "yes") if v is True else (tl(lang, "v_no"), "no") if v is False else (tl(lang, "v_notsaid"), "none")
    rows = [(tl(lang, "l_retail"), *yn(f.retail)), (tl(lang, "l_makes"), *yn(f.makes_food))]
    if f.online is not None:
        rows.append((tl(lang, "l_online"), *yn(f.online)))
    if f.imports is not None:
        rows.append((tl(lang, "l_imports"), *yn(f.imports)))
    tv = turnover_text(f, lang)
    rows.append((tl(lang, "l_turnover"), tv, "none" if f.turnover is None and not f.band else "yes"))
    rows.append((tl(lang, "l_registered"), *yn(f.registered)))
    rows.append((tl(lang, "l_fee"), *yn(f.fee_paid)))
    return rows


def facts_grid(f: Facts, lang: str) -> str:
    return '<div class="facts">' + "".join(
        f'<div class="fact"><span class="k">{esc(k)}</span><span class="v {cls}">{esc(v)}</span></div>' for k, v, cls in describe(f, lang)) + "</div>"


def reason_text(c: dict) -> str:
    m = {
        "makes-food": "The shop makes or cooks food. A person needs to check this.",
        "imports": "The shop imports food. A person needs to check this.",
        "online": "The shop sells online. A person needs to check this.",
        "not-retail": "Not a food retail shop. A person needs to check this.",
        "owner-correction": "The owner said the answer was wrong.",
        "asked-person": "The owner asked to talk to a person.",
        "flagged": "The owner asked for a person.",
    }
    return m.get(c["reason"], m["flagged"]) + (f" Owner ticked: {c['extra']}." if c["extra"] else "")


def answer_sentence(d, lang: str) -> str:
    return tl(lang, "result", tier=d.tier["name"][lang], fee=inr(d.fee))


# --------------------------------------------------------------------------
# chrome: strip, blobs, top bar, stepper
# --------------------------------------------------------------------------
def chrome() -> None:
    st.markdown(build_css(), unsafe_allow_html=True)
    H(BLOBS)
    H(STRIP)
    with st.container(key="topbar"):
        c1, c2 = st.columns([1.3, 1])
        with c1:
            name = "दुकान दोस्त" if S.lang == "hi" else "Dukaan Dost"
            H(f'<div class="brand"><span class="logo" aria-hidden="true">DD</span><span>{name}<small>Team Glitch</small></span></div>')
        with c2:
            if "lang_ctl" not in S:
                S["lang_ctl"] = "हिंदी" if S.lang == "hi" else "English"
            st.segmented_control("Language", ["हिंदी", "English"], key="lang_ctl", on_change=on_lang, label_visibility="collapsed")


def stepper(screen: str) -> None:
    idx = {"poster": 0, "language": 1, "start": 2, "confirm": 3, "answer": 4, "coming-later": 4, "handoff": 5, "helpdesk": 5}[screen]
    labels = [t("step_scan"), t("step_lang"), t("step_tell"), t("step_confirm"), t("step_answer"), t("step_help")]
    out = ['<div class="stepper" role="list" aria-label="Progress">']
    for i, lab in enumerate(labels):
        cls = "done" if i < idx else "active" if i == idx else ""
        mark = "✓" if i < idx else str(i + 1)
        out.append(f'<div class="step {cls}" role="listitem"><i>{mark}</i><span>{esc(lab)}</span></div>')
        if i < len(labels) - 1:
            out.append(f'<div class="bar {"done" if i < idx else ""}"></div>')
    out.append("</div>")
    H("".join(out))


# --------------------------------------------------------------------------
# screens
# --------------------------------------------------------------------------
def screen_poster() -> None:
    words = "Do you sell food? Check which <em>registration</em> you need.".split(" ")
    h1 = " ".join(f'<span style="animation-delay:{0.15 + i * 0.07:.2f}s">{w}</span>' for i, w in enumerate(words))
    H(f"""
    <div class="poster">
      <span class="kicker">Food shop check</span>
      {shopfront_html()}
      <h1 lang="en">{h1}</h1>
      <p class="hi" lang="hi">क्या आप खाना बेचते हैं? जानिए आपको कौन-सा रजिस्ट्रेशन चाहिए।</p>
      <div class="qrbox" role="img" aria-label="QR code placeholder">
        <span class="dots"></span>
        <span class="corner c1"></span><span class="corner c2"></span><span class="corner c3"></span><span class="corner c4"></span>
        <span class="scan"></span>
        <div class="label"><b>QR</b></div>
      </div>
      <p class="team">Team Glitch, BIT Mesra · Case: One Window, Many Services · ProdExpo 6.0, IIM Calcutta</p>
    </div>""")
    st.container(key="gap_poster", height=6, border=False)
    with st.container(key="cta_scan"):
        st.button("Scan (demo)", type="primary", use_container_width=True, on_click=go, args=("language",), key="btn_scan")


def screen_language() -> None:
    H(f"""<div class="lang-hero">
      <div class="bubbles" aria-hidden="true"><span>अ</span><span>A</span></div>
      <h2 lang="hi">{esc(T["hi"]["lang_title"])}</h2>
      <h2 lang="en" style="font-size:22px">{esc(T["en"]["lang_title"])}</h2>
      <p class="sub">{esc(T["hi"]["lang_sub"])}<br>{esc(T["en"]["lang_sub"])}</p></div>""")
    st.container(key="gap_lang", height=6, border=False)
    with st.container(key="lang_cards"):
        st.button(T["hi"]["lang_btn_hi"], key="btn_lang_hi", type="primary", use_container_width=True, on_click=pick_lang, args=("hi",))
        st.button(T["en"]["lang_btn_en"], key="btn_lang_en", use_container_width=True, on_click=pick_lang, args=("en",))


VOICE_JS = """
(function(){
var W=window.__dd=window.__dd||{rec:null};
var SR=window.SpeechRecognition||window.webkitSpeechRecognition;
function el(){return document.getElementById('dd-mic');}
function msg(m){var e=document.getElementById('dd-mic-msg');if(e){e.textContent=m;}}
function lab(on){var b=el();if(!b){return;}b.classList.toggle('on',on);var l=b.querySelector('.mic-label');if(l){l.textContent=b.getAttribute(on?'data-on':'data-idle');}}
var b0=el();
if(b0&&!SR){b0.disabled=true;msg(b0.getAttribute('data-none'));}
function send(text){
var inp=document.querySelector('.st-key-voice_in input');
if(!inp){return;}
var set=Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set;
set.call(inp,text);
inp.dispatchEvent(new Event('input',{bubbles:true}));
['keydown','keypress','keyup'].forEach(function(n){inp.dispatchEvent(new KeyboardEvent(n,{key:'Enter',code:'Enter',keyCode:13,which:13,bubbles:true}));});
inp.blur();
}
if(!W.bound){
W.bound=true;
function nokb(){document.querySelectorAll('[data-testid="stSelectbox"] input').forEach(function(i){if(i.getAttribute('inputmode')!=='none'){i.setAttribute('inputmode','none');}});}
nokb();new MutationObserver(nokb).observe(document.body,{childList:true,subtree:true});
document.addEventListener('click',function(e){
var b=e.target.closest?e.target.closest('#dd-mic'):null;
if(!b||b.disabled){return;}
if(W.rec){try{W.rec.stop();}catch(x){}return;}
var S2=window.SpeechRecognition||window.webkitSpeechRecognition;
if(!S2){return;}
var r=new S2();
r.lang=b.getAttribute('data-lang')||'en-IN';
r.interimResults=true;r.continuous=false;r.maxAlternatives=1;
var text='',err='',silent=b.getAttribute('data-silent'),denied=b.getAttribute('data-denied'),done=b.getAttribute('data-done');
r.onresult=function(ev){var s='';Array.prototype.forEach.call(ev.results,function(x){s+=x[0].transcript;});text=s;msg(s);};
r.onerror=function(ev){err=ev.error||'';};
r.onend=function(){W.rec=null;lab(false);
if(text.trim()){msg(done);send(text.trim());}
else if(err==='not-allowed'||err==='service-not-allowed'){msg(denied);}
else{msg(silent);}};
W.rec=r;lab(true);msg('');
try{r.start();}catch(x){W.rec=null;lab(false);msg(silent);}
});
}
})();
"""


def voice_block() -> None:
    attrs = {
        "data-lang": "hi-IN" if S.lang == "hi" else "en-IN", "data-idle": t("voice_idle"), "data-on": t("voice_on"),
        "data-none": t("voice_none"), "data-silent": t("voice_silent"), "data-denied": t("voice_denied"), "data-done": t("voice_done"),
    }
    a = " ".join(f'{k}="{esc(v)}"' for k, v in attrs.items())
    js = "".join(line.strip() for line in VOICE_JS.strip().splitlines())
    st.html(f'''<button id="dd-mic" type="button" class="mic-btn" {a}><span class="mic-ico" aria-hidden="true"></span><span class="mic-label">{esc(t("voice_idle"))}</span></button>
      <p id="dd-mic-msg" class="mic-msg" aria-live="polite">{esc(t("voice_hint"))}</p><script>{js}</script>''', unsafe_allow_javascript=True)


def question(n: int, name: str, text_key: str, answered: bool) -> None:
    box = f"card_q_ok_{name}" if answered else f"card_q_{name}"
    with st.container(key=box):
        mark = '<span class="q-num ok">✓</span>' if answered else f'<span class="q-num">{n}</span>'
        H(f'<div class="q-head">{mark}<span class="q-text">{esc(t(text_key))}</span></div>')
        ids = options_for(name)
        labels = [opt_label(name, i, S.lang) for i in ids]
        val = S.ans.get(name)
        idx = ids.index(val) if val in ids else None
        sel = st.selectbox(t(text_key), labels, index=idx, key=wkey(name), placeholder=t("tap_to_choose"), label_visibility="collapsed")
        if sel is None:
            S.ans.pop(name, None)
        else:
            S.ans[name] = ids[labels.index(sel)]


def screen_start() -> None:
    H(f'<h2 class="page-title">{esc(t("start_title"))}</h2>')
    if "story" not in S:
        S["story"] = ""
    if "consent_box" not in S:
        S["consent_box"] = False

    with st.container(key="card_voice"):
        H(f'<p class="lbl" style="margin:0 0 10px">{esc(t("voice_title"))}</p>')
        voice_block()
        H(f'<p class="mic-privacy">{esc(t("voice_privacy"))}</p>')
        if S.heard:
            H(f'<div class="heard"><b>{esc(t("heard"))}</b>{esc(S.heard)}</div>')
        extra = f'<br><span lang="hi">{esc(t("sim_note"))}</span>' if S.lang == "hi" else ""
        H(f'<div class="info" style="font-size:15.5px;margin-top:12px">In this demo, AI understanding is simulated with simple keyword rules.{extra}</div>')
        st.text_input("voice transcript", key="voice_in", on_change=on_voice, label_visibility="collapsed")

    H(f'<div class="or-line">{esc(t("or_pick"))}</div>')

    # which questions are visible, from live widget values
    show_daily = cur("sales") == "daily"
    show_fee = cur("reg") == "yes" or cur("fee") is not None
    names = ["shop", "makes", "ext", "sales"] + (["daily"] if show_daily else []) + ["reg"] + (["fee"] if show_fee else [])
    total = len(names)
    done = sum(1 for n in names if cur(n) is not None)
    pct = int(done / total * 100)
    H(f'<div class="progress"><span>{esc(t("answered", n=done, m=total))}</span><div class="track"><div class="fill" style="width:{pct}%"></div></div></div>')

    qtext = {"shop": "q_shop", "makes": "q_make", "ext": "q_ext", "sales": "q_sales", "daily": "q_daily", "reg": "q_reg", "fee": "q_fee"}
    for i, n in enumerate(names, 1):
        question(i, n, qtext[n], cur(n) is not None)

    with st.expander(t("try_example")):
        st.text_area(t("type_label"), key="story", placeholder=t("placeholder"), height=110)
        st.button(t("use_words"), key="btn_use_words", on_click=use_words, use_container_width=True)
        H(f'<p class="lbl" style="margin:.6rem 0 0">{esc(t("pick_example"))}</p>')
        with st.container(key="chips"):
            for i, c in enumerate(CHIPS):
                st.button(c, key=f"chip_{i}", on_click=pick_chip, args=(i,), use_container_width=True)

    H(f'<p class="small">{esc(t("privacy"))}</p>')
    with st.container(key="card_consent"):
        consent = st.checkbox(t("consent"), key="consent_box")
    any_answer = any(cur(n) is not None for n in names)
    ready = bool(consent and any_answer)
    st.button(t("check"), type="primary", use_container_width=True, disabled=not ready, on_click=do_check, key="btn_check")
    if not ready:
        H(f'<p class="small">{esc(t("start_gate"))}</p>')


def tag_html(state: str) -> str:
    cls = {"need": "need", "est": "need", "opt": "opt", "ok": ""}[state]
    label = {"need": t("tag_need"), "est": t("tag_est"), "opt": t("tag_opt"), "ok": t("tag_ok")}[state]
    return f'<span class="tag {cls}">{esc(label)}</span>'


def row_head(question: str, state: str) -> None:
    H(f'<div class="row-h"><span class="q">{esc(question)}</span>{tag_html(state)}</div>')


def seg(attr: str, options: dict, current) -> None:
    key = f"seg_{attr}_{S.run}"
    default = {True: "true", False: "false"}.get(current)
    st.segmented_control(attr, list(options), default=default, key=key, format_func=lambda v: options[v],
                         on_change=set_fact, args=(attr, key), label_visibility="collapsed")


def band_buttons(f: Facts) -> None:
    H(f'<p class="small">{esc(t("choose_band"))}</p>')
    for b in ("basic", "state", "central"):
        st.button(t(f"band_{b}"), key=f"band_{b}_{S.run}", type="primary" if f.band == b else "secondary",
                  use_container_width=True, on_click=pick_band, args=(b,))


def screen_confirm() -> None:
    f, d = S.facts, decide(S.facts)
    H(f'<h2 class="page-title">{esc(t("confirm_title"))}</h2>')
    with st.container(key="card_said"):
        H(f'<p class="small" style="margin:0">{esc(t("you_wrote"))}</p><div class="said">{esc(S.text)}</div>')
        st.button(t("edit_text"), key="btn_edit", type="tertiary", on_click=go, args=("start",))

    yn = {"true": t("yes"), "false": t("no")}
    yns = dict(yn)

    if f.retail is not True:
        with st.container(key=f"row_{'need' if f.retail is None else 'ok'}_retail"):
            row_head(t("q_retail"), "need" if f.retail is None else "ok")
            seg("retail", yn, f.retail)

    with st.container(key=f"row_{'need' if f.makes_food is None else 'ok'}_makes"):
        row_head(t("q_makes"), "need" if f.makes_food is None else "ok")
        seg("makes_food", {"false": t("only_sell"), "true": t("also_make")}, f.makes_food)
        for attr, label in (("online", t("also_online")), ("imports", t("also_import"))):
            k = f"tog_{attr}_{S.run}"
            st.toggle(label, value=f.__dict__[attr] is True, key=k, on_change=set_toggle, args=(attr, k))

    # turnover
    tstate = "ok"
    if f.band or (f.turnover is not None and not f.estimated) or (f.turnover is not None and f.estimate_confirmed):
        tstate = "ok"
    elif f.turnover is not None:
        tstate = "est"
    else:
        tstate = "need"
    if S.change_turnover:
        tstate = "need" if not f.band else "ok"
    with st.container(key=f"row_{'ok' if tstate == 'ok' else 'need'}_turnover"):
        row_head(t("q_turnover"), tstate)
        if S.change_turnover or (f.turnover is None and not f.band):
            if f.multi_amount and not f.band:
                H(f'<p class="err">{esc(t("multi_amount"))}</p>')
            band_buttons(f)
        elif f.band:
            H(f'<div class="said">{esc(t("band_" + f.band))}</div>')
            st.button(t("change"), key=f"chg_{S.run}", type="tertiary", on_click=start_change_turnover)
        elif f.estimated:
            per = t("per_day") if f.freq == "day" else t("per_month")
            n = 365 if f.freq == "day" else 12
            line = t("estimate_line", a=f"₹{inr(f.raw_amount)}", per=per, y=f"₹{inr(f.turnover)}", n=n)
            H(f'<div class="said">{esc(line)}</div>')
            if f.estimate_confirmed:
                st.button(t("change"), key=f"chg_{S.run}", type="tertiary", on_click=start_change_turnover)
            else:
                H(f'<p class="lbl">{esc(t("is_right"))}</p>')
                c1, c2 = st.columns(2)
                c1.button(t("yes_right"), key=f"est_yes_{S.run}", type="primary", use_container_width=True, on_click=estimate_yes)
                c2.button(t("no_choose"), key=f"est_no_{S.run}", use_container_width=True, on_click=start_change_turnover)
        else:
            H(f'<div class="said">{esc(t("understood_amount", x=human(f.turnover, S.lang, T[S.lang])))}</div>')
            st.button(t("change"), key=f"chg_{S.run}", type="tertiary", on_click=start_change_turnover)

    reg_need = d.status == "ask" and "registered" in d.missing
    with st.container(key=f"row_{'need' if reg_need else 'ok'}_registered"):
        row_head(t("q_registered"), "need" if reg_need else ("opt" if f.registered is None else "ok"))
        seg("registered", {"true": t("yes"), "false": t("no")}, f.registered)
    if f.registered is True or f.fee_paid is not None:
        with st.container(key="row_ok_fee"):
            row_head(t("q_fee"), "opt" if f.fee_paid is None else "ok")
            seg("fee_paid", {"true": t("yes"), "false": t("no")}, f.fee_paid)

    ok = d.status != "ask"
    st.button(t("confirm_btn"), type="primary", use_container_width=True, disabled=not ok, on_click=do_confirm, key="btn_confirm")
    if not ok:
        H(f'<p class="small">{esc(t("confirm_help"))}</p>')


def listen_component(text: str, lang: str, labels: tuple[str, str]) -> None:
    """Browser speech synthesis. The button hides itself when the browser has none."""
    payload = json.dumps({"text": text, "lang": "hi-IN" if lang == "hi" else "en-IN", "listen": labels[0], "stop": labels[1]}, ensure_ascii=False)
    st.iframe(f"""
    <style>
      html,body{{margin:0;background:transparent;font-family:'Atkinson Hyperlegible','Noto Sans Devanagari',system-ui,sans-serif;}}
      button{{width:100%;min-height:58px;border-radius:16px;border:2px solid #0d5c53;background:#fff;color:#0d5c53;font:700 19px 'Atkinson Hyperlegible','Noto Sans Devanagari',sans-serif;
        cursor:pointer;display:flex;align-items:center;justify-content:center;gap:10px;transition:transform .15s, background .2s;}}
      button:hover{{background:#eefaf6;transform:translateY(-2px);}}
      button.on{{background:#0d5c53;color:#fff;}}
      .eq{{display:inline-flex;align-items:flex-end;gap:3px;height:18px;}}
      .eq i{{display:block;width:4px;height:100%;border-radius:2px;background:currentColor;transform:scaleY(.4);transform-origin:bottom;}}
      button.on .eq i{{animation:eq .9s ease-in-out infinite;}}
      .eq i:nth-child(2){{animation-delay:.15s}} .eq i:nth-child(3){{animation-delay:.3s}}
      @keyframes eq{{0%,100%{{transform:scaleY(.3)}}50%{{transform:scaleY(1)}}}}
    </style>
    <button id="b" type="button"><span class="eq"><i></i><i></i><i></i></span><span id="t"></span></button>
    <script>
      const P = {payload};
      const b = document.getElementById('b'), tx = document.getElementById('t');
      tx.textContent = P.listen;
      const ok = 'speechSynthesis' in window && typeof SpeechSynthesisUtterance === 'function';
      if (!ok) {{
        try {{ window.frameElement.style.display = 'none'; window.frameElement.parentElement.style.display = 'none'; }} catch (e) {{ document.body.style.display = 'none'; }}
      }}
      let speaking = false;
      function done() {{ speaking = false; b.classList.remove('on'); tx.textContent = P.listen; }}
      b.addEventListener('click', () => {{
        try {{
          if (speaking) {{ speechSynthesis.cancel(); done(); return; }}
          const u = new SpeechSynthesisUtterance(P.text); u.lang = P.lang; u.onend = u.onerror = done;
          speaking = true; b.classList.add('on'); tx.textContent = P.stop; speechSynthesis.speak(u);
        }} catch (e) {{ done(); }}
      }});
    </script>""", height=64)


def screen_answer() -> None:
    f, d = S.facts, decide(S.facts)
    lang = S.lang
    sentence = answer_sentence(d, lang)
    if d.warn == "suspended":
        H(f"""<div class="alert" role="alert">
          <span class="ico" aria-hidden="true"></span>          <div><strong>{esc(t("suspended_title"))}</strong><span>{esc(t("suspended_body"))}</span></div></div>""")
    fee_fmt = inr(d.fee)
    H(f"""<div class="result">
      <div class="check-badge"><i></i></div>
      <p class="eyebrow">{esc(t("reg_type"))}</p>
      <h2 class="tier">{esc(d.tier["name"][lang])}</h2>
      <div class="fee-wrap"><span class="fee-num" style="--target:{d.fee}"><span class="fee-count" aria-hidden="true">₹</span><span class="fee-final">₹{fee_fmt}</span></span>
        <span class="per">{esc(t("per_year"))}</span></div>
      <p class="sentence">{esc(sentence)}</p></div>""")
    if d.warn == "check-fee":
        H(f'<div class="info">{esc(t("check_fee"))}</div>')
    with st.container(key="card_next"):
        H(f"""<p class="lbl" style="margin:0 0 8px">{esc(t("next_step"))}</p>
        <dl class="kv"><dt>{esc(t("docs"))}</dt><dd>{esc(t("check_on_foscos"))}</dd><dt>{esc(t("due"))}</dt><dd>{esc(t("check_on_foscos"))}</dd></dl>
        <div class="meta" style="margin-top:12px"><span class="pill done">{esc(t("checked_on", d=RULES["checked_on"]))}</span></div>
        <p class="lbl" style="margin:12px 0 0">{esc(t("officer"))}</p>""")
    with st.container(key="card_facts"):
        H(f'<p class="lbl" style="margin:0 0 8px">{esc(t("understood"))}</p>{facts_grid(f, lang)}')

    spoken = sentence + (" " + t("suspended_body") if d.warn == "suspended" else "")
    listen_component(spoken, lang, (t("listen"), t("stop")))
    with st.container(key="danger_btn"):
        st.button(t("wrong"), key="btn_wrong", use_container_width=True, on_click=toggle_wrong)
    if S.wrong_open:
        with st.container(key="card_wrong"):
            H(f'<div class="wrong-box"><h3>{esc(t("wrong_title"))}</h3></div>')
            for k in ("fry", "cook", "online", "other"):
                st.checkbox(t(f"w_{k}"), key=f"w_{k}")
            if S.wrong_err:
                H(f'<p class="err">{esc(t("wrong_none"))}</p>')
            c1, c2 = st.columns(2)
            with c1:
                with st.container(key="danger_send"):
                    st.button(t("send_person"), key="btn_send_wrong", type="primary", use_container_width=True, on_click=send_wrong)
            c2.button(t("close"), key="btn_close_wrong", use_container_width=True, on_click=toggle_wrong)
    st.button(t("person"), key="btn_person", use_container_width=True, on_click=ask_person)
    st.button(t("hide_summary") if S.show_summary else t("show_summary"), key="btn_summary", use_container_width=True, on_click=toggle_summary)
    if S.show_summary:
        rows = describe(f, lang) + [(t("reg_type"), d.tier["name"][lang], "yes"), (t("yearly_fee"), f"₹{fee_fmt} {t('per_year')}", "yes")]
        dl = "".join(f"<dt>{esc(k)}</dt><dd>{esc(v)}</dd>" for k, v, _ in rows)
        warn = f'<p><strong>{esc(t("suspended_title"))}.</strong> {esc(t("suspended_body"))}</p>' if d.warn == "suspended" else ""
        H(f"""<div class="paper"><h3>{esc(t("summary_title"))}</h3><dl class="kv">{dl}</dl>{warn}
        <p>{esc(t("next_step"))}</p><p class="small">{esc(t("checked_on", d=RULES["checked_on"]))} · {esc(t("officer"))}</p>
        <p class="small">Student concept. Not an official FSSAI product. Demo data.</p></div>""")
    with st.container(key="card_sources"):
        links = "".join(f'<a class="src" href="{esc(url)}" target="_blank" rel="noopener"><b>{esc(t("src_" + k))}</b><span aria-hidden="true">↗</span></a>'
                        for k, url in RULES["source"].items())
        H(f'<p class="lbl" style="margin:0">{esc(t("sources"))}</p>{links}<p class="small" style="margin:10px 0 0">Rules version: {esc(RULES["version"])}</p>')
    st.button(t("later"), key="btn_later", type="tertiary", on_click=go, args=("coming-later",))


def screen_handoff() -> None:
    c = S.case
    H(f"""<div class="helper"><div class="avatar"><span class="ico"></span></div>
      <h2>{esc(t("unsure"))}</h2></div>""")
    with st.container(key="card_case"):
        H(f"""<p class="small" style="margin:0">{esc(t("case_no"))}</p><div class="case-no">{esc(c["id"])}</div>
        <p class="lbl" style="margin:6px 0 0">{esc(t("target"))}</p><p class="small" style="margin:2px 0 0">{esc(t("demo_only"))}</p>""")
    with st.container(key="card_helper"):
        H(f'<p class="lbl" style="margin:0 0 8px">{esc(t("helper_sees"))}</p><div class="said" style="margin-bottom:12px">{esc(c["said"])}</div>{facts_grid(c["facts"], S.lang)}')
    st.button(t("open_helpdesk"), type="primary", key="btn_to_help", use_container_width=True, on_click=go, args=("helpdesk",))
    st.button(t("start_again"), key="btn_restart", use_container_width=True, on_click=restart)


def screen_helpdesk() -> None:
    open_n = sum(1 for c in S.cases if c["status"] == "open")
    res_n = len(S.cases) - open_n
    H('<h2 class="page-title">Helpdesk view (demo)</h2>')
    H(f"""<div class="stats">
      <div class="stat open"><b style="--target:{open_n}"><span class="raw">{open_n}</span></b><span>Open cases</span></div>
      <div class="stat"><b style="--target:{res_n}"><span class="raw">{res_n}</span></b><span>Resolved</span></div></div>
      <p class="small">Demo cases only. They are kept in this browser session and nowhere else.</p>""")
    for c in S.cases:
        done = c["status"] == "resolved"
        with st.container(key=f"case_{'res' if done else 'open'}_{c['id']}"):
            H(f"""<div class="case-h"><h3>{esc(c["id"])}</h3><span class="pill {"done" if done else ""}">{"Resolved" if done else "Open"}</span></div>
            <p class="small" style="margin:8px 0 4px">Owner said</p><div class="said">{esc(c["said"])}</div>
            <p class="small" style="margin:12px 0 6px">What was understood</p>{facts_grid(c["facts"], "en")}
            <p class="small" style="margin:12px 0 2px">Why a person is needed</p><p style="margin:0">{esc(reason_text(c))}</p>""")
            st.button("Resolved" if done else "Mark resolved", key=f"res_{c['id']}", type="secondary" if done else "primary",
                      disabled=done, use_container_width=True, on_click=resolve, args=(c["id"],))
    st.button(t("start_again"), key="btn_restart2", use_container_width=True, on_click=restart)


def screen_later() -> None:
    badge = '<span class="ribbon">Coming later</span>'
    H('<h2 class="page-title">Coming later</h2><p class="small">These are concepts. None of them is built in this demo.</p>')
    H(f"""<div class="later-card"><div class="later-h"><h3>The same helper on WhatsApp</h3>{badge}</div>
      <div class="chat" aria-label="Mock chat">
        <div class="bubble me" style="--i:0">Kirana dukaan, saal ka 8 lakh.</div>
        <div class="bubble bot" style="--i:1">Kya aap kuch banate ya talte bhi hain?</div>
        <div class="bubble me" style="--i:2">Haan, samosa talte hain.</div>
        <div class="bubble bot" style="--i:3">Ek vyakti aapki madad karega. Abhi koi paisa na dein.</div>
        <div class="typing" aria-hidden="true"><i></i><i></i><i></i></div>
      </div>
      <p class="small" style="margin:0">Mock chat. Needs government approval, Meta business verification and owner opt-in.</p></div>""")
    H(f"""<div class="later-card"><div class="later-h"><h3>Phone line for basic phones</h3>{badge}</div>
      <div class="eq" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></div>
      <p style="margin:0">The owner calls, speaks in Hindi and hears the same answer read aloud. No smartphone is needed.</p></div>""")
    H(f"""<div class="later-card"><div class="later-h"><h3>CSC guided mode</h3>{badge}</div>
      <p style="margin:0">A relative or CSC operator sits with the owner and runs the same steps on one screen.</p></div>""")
    H(f"""<div class="later-card"><div class="later-h"><h3>Fee reminders</h3>{badge}</div>
      <p style="margin:0 0 6px">Only for owners who opt in.</p>
      <div class="chat"><div class="bubble bot" style="--i:0;max-width:100%">
        <span class="bell" aria-hidden="true"></span>
        Reminder (mock): please check your yearly fee status on FoSCoS.</div></div>
      <span class="switch" aria-hidden="true"><i></i> Opt in (concept)</span></div>""")
    back = "answer" if (S.facts is not None and decide(S.facts).status == "result") else "start"
    st.button(t("back"), key="btn_back_later", use_container_width=True, on_click=go, args=(back,))


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------
chrome()
screen = guard()
S.screen = screen
stepper(screen)

{"poster": screen_poster, "language": screen_language, "start": screen_start, "confirm": screen_confirm, "answer": screen_answer,
 "handoff": screen_handoff, "helpdesk": screen_helpdesk, "coming-later": screen_later}[screen]()

if screen != "poster":
    H('<p class="footer">Team Glitch, BIT Mesra · Case: One Window, Many Services · ProdExpo 6.0, IIM Calcutta</p>')

if S.scroll:
    S.scroll = False
    st.iframe("<script>try{const m=window.parent.document.querySelector('[data-testid=\"stMain\"]');if(m)m.scrollTo({top:0,behavior:'smooth'});}catch(e){}</script>", height=1)
