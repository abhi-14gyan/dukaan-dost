"""All CSS and decorative HTML for Dukaan Dost. No logic here.

Animation rules live inside a prefers-reduced-motion media query, so the page is
complete and readable at rest and with motion turned off.
"""

CSS = r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Baloo+2:wght@600;700;800&family=Atkinson+Hyperlegible:wght@400;700&family=Noto+Sans+Devanagari:wght@400;600;700&display=swap');

:root{
  --ink:#0c2f2c; --muted:#4a6964; --teal:#0d5c53; --teal2:#12806f; --mint:#d8f2ea; --mint2:#eefaf6;
  --gold:#f4b400; --gold2:#ffd35c; --goldsoft:#fff3c9; --cream:#fffdf6; --line:#cfe5dd;
  --danger:#c0392b; --dangersoft:#fdecea; --ok:#1b7a47;
  --display:'Baloo 2','Noto Sans Devanagari',system-ui,sans-serif;
  --body:'Atkinson Hyperlegible','Noto Sans Devanagari',system-ui,sans-serif;
  --shadow:0 14px 34px rgba(13,92,83,.13), 0 2px 8px rgba(13,92,83,.08);
}

/* ---------- base ---------- */
.stApp{
  background:
    radial-gradient(1100px 560px at 6% -8%, #d3f1e7 0%, transparent 62%),
    radial-gradient(900px 520px at 104% 2%, #ffefb8 0%, transparent 58%),
    linear-gradient(180deg,#f6fbf8 0%,#edf7f2 55%,#faf6e8 100%);
  color:var(--ink);
}
.stApp, .stApp p, .stApp label, .stApp li, .stApp textarea, .stApp input, .stApp button, .stApp a, .stApp div{
  font-family:var(--body);
}
[data-testid="stIconMaterial"], .material-symbols-rounded, [class*="material-symbols"]{
  font-family:'Material Symbols Rounded' !important;
}
[data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"], #MainMenu, footer{display:none !important;}
[data-testid="stMain"]{position:relative; z-index:1;}
[data-testid="stMainBlockContainer"]{max-width:700px; padding:4.2rem 1.1rem 4rem;}
[data-stale="true"]{opacity:1 !important;}
h1,h2,h3{font-family:var(--display) !important; color:var(--ink); letter-spacing:-.01em; text-wrap:balance;}
.page-title{font:800 clamp(28px,6.5vw,38px)/1.12 var(--display); margin:.2rem 0 .2rem; color:var(--ink);}
.page-title::after{content:""; display:block; width:74px; height:6px; border-radius:6px; margin-top:10px;
  background:linear-gradient(90deg,var(--gold),var(--teal2));}
.small{font-size:15.5px; color:var(--muted);}
.lbl{font-weight:700;}
a{color:var(--teal);}
:focus-visible{outline:3px solid var(--gold) !important; outline-offset:2px;}

/* ---------- background blobs ---------- */
.bg-blobs{position:fixed; inset:0; z-index:0; pointer-events:none; overflow:hidden;}
.bg-blobs span{position:absolute; border-radius:50%; filter:blur(58px); opacity:.5;}
.bg-blobs .b1{width:360px;height:360px;background:#9ee0cf;top:8%;left:-120px;}
.bg-blobs .b2{width:300px;height:300px;background:#ffe08a;top:48%;right:-110px;}
.bg-blobs .b3{width:280px;height:280px;background:#b8e8dc;bottom:-90px;left:34%;}

/* ---------- disclaimer strip (every screen) ---------- */
.strip{position:fixed; top:0; left:0; right:0; z-index:1000; text-align:center; padding:9px 14px;
  font:700 14px/1.3 var(--body); color:var(--ink); background:var(--goldsoft); border-bottom:2px solid var(--gold);
  overflow:hidden; isolation:isolate;}
@media (max-width:480px){.strip{font-size:12.2px; padding:8px 8px;}}
.strip::after{content:""; position:absolute; inset:0; z-index:-1; background:linear-gradient(100deg,transparent 30%,rgba(255,255,255,.7) 50%,transparent 70%); transform:translateX(-120%);}

/* ---------- top bar ---------- */
.st-key-topbar [data-testid="stHorizontalBlock"]{flex-wrap:nowrap !important; align-items:center; gap:.5rem;}
.st-key-topbar [data-testid="stColumn"]{min-width:0 !important;}
.brand{display:flex; align-items:center; gap:10px; font:800 23px/1.1 var(--display); color:var(--ink); white-space:nowrap;}
.logo{flex:none; width:44px; height:44px; display:grid; place-items:center; border-radius:14px; color:#fff; font:800 19px var(--display);
  background:linear-gradient(135deg,var(--teal),var(--teal2)); box-shadow:0 8px 18px rgba(13,92,83,.3); position:relative; overflow:hidden;}
.logo::after{content:""; position:absolute; inset:-40% 40% auto -40%; height:200%; background:rgba(255,255,255,.28); transform:rotate(25deg);}
.brand small{display:block; font:700 11.5px/1 var(--body); color:var(--muted); letter-spacing:.14em; text-transform:uppercase; margin-top:4px;}

/* ---------- stepper ---------- */
.stepper{display:flex; align-items:center; margin:.9rem 0 1.1rem; padding:12px 14px; border-radius:18px;
  background:rgba(255,255,255,.7); border:1px solid rgba(255,255,255,.95); box-shadow:var(--shadow); backdrop-filter:blur(8px);}
.step{display:flex; flex-direction:column; align-items:center; gap:4px; min-width:0; flex:0 0 auto;}
.step i{width:30px; height:30px; border-radius:50%; display:grid; place-items:center; font:700 14px var(--body); font-style:normal;
  background:#e3efe9; color:var(--muted); border:2px solid #d3e4dc; position:relative;}
.step span{font:700 12px var(--body); color:var(--muted);}
.step.done i{background:var(--teal); color:#fff; border-color:var(--teal);}
.step.active i{background:var(--gold); color:#2a2000; border-color:var(--gold);}
.step.active span{color:var(--ink);}
.bar{flex:1 1 auto; height:4px; margin:0 6px 18px; border-radius:4px; background:#dcebe5; position:relative; overflow:hidden;}
.bar.done::after{content:""; position:absolute; inset:0; background:linear-gradient(90deg,var(--teal),var(--teal2));}

/* ---------- buttons ---------- */
[data-testid^="stBaseButton"]{border-radius:16px !important; min-height:58px; font:700 19px/1.2 var(--body) !important;
  transition:transform .15s ease, box-shadow .2s ease, background .2s ease, border-color .2s ease;}
[data-testid^="stBaseButton"] p{font:inherit !important; margin:0;}
[data-testid="stBaseButton-primary"]{background:linear-gradient(135deg,var(--teal),var(--teal2)) !important; color:#fff !important;
  border:0 !important; box-shadow:0 10px 22px rgba(13,92,83,.28);}
[data-testid="stBaseButton-primary"]:hover{transform:translateY(-2px); box-shadow:0 14px 28px rgba(13,92,83,.34);}
[data-testid="stBaseButton-primary"]:active{transform:scale(.98);}
[data-testid="stBaseButton-primary"]:disabled{opacity:.45; box-shadow:none; transform:none;}
[data-testid="stBaseButton-secondary"]{background:#fff !important; color:var(--teal) !important; border:2px solid var(--teal) !important;}
[data-testid="stBaseButton-secondary"]:hover{background:var(--mint2) !important; transform:translateY(-2px); box-shadow:0 10px 22px rgba(13,92,83,.16);}
[data-testid="stBaseButton-secondary"]:active{transform:scale(.98);}
[data-testid="stBaseButton-secondary"]:disabled{opacity:.5;}
[data-testid="stBaseButton-tertiary"]{color:var(--teal) !important; text-decoration:underline; min-height:48px;}

.st-key-cta_scan button, .st-key-cta_scan [data-testid^="stBaseButton"]{background:linear-gradient(135deg,var(--gold2),var(--gold)) !important; color:#2a2000 !important;
  min-height:68px; font-size:22px !important; box-shadow:0 12px 26px rgba(244,180,0,.45);}
.st-key-danger_btn [data-testid^="stBaseButton"]{border-color:var(--danger) !important; color:var(--danger) !important;}
.st-key-danger_btn [data-testid^="stBaseButton"]:hover{background:var(--dangersoft) !important;}

[data-testid^="stBaseButton"] [data-testid="stMarkdownContainer"], [data-testid="stButtonGroup"] [data-testid="stMarkdownContainer"]{font:inherit !important; width:100%;}
[data-testid="stButtonGroup"]{display:flex !important; flex-direction:row !important; width:100%;}
.st-key-topbar [data-testid="stColumn"]:last-child [data-testid="stElementContainer"]{display:flex; justify-content:flex-end;}
.st-key-topbar [data-testid="stElementContainer"]{background:transparent !important;}

/* ---------- inputs ---------- */
[data-testid="stTextArea"] textarea{font:400 19px/1.45 var(--body) !important; border-radius:16px; border:2px solid var(--line) !important; background:#fff !important;
  min-height:140px; padding:14px; color:var(--ink);}
[data-testid="stTextArea"] textarea:focus{border-color:var(--teal2) !important; box-shadow:0 0 0 4px rgba(18,128,111,.18) !important;}
[data-testid="stTextArea"] label p, [data-testid="stCheckbox"] label p, [data-testid="stToggle"] label p{font:400 17.5px/1.45 var(--body) !important;}
[data-testid="stTextArea"] label p{font-weight:700 !important;}
[data-testid="stCheckbox"] label{align-items:flex-start; gap:6px;}
[data-testid="stCheckbox"] [data-baseweb="checkbox"] > span:first-child{width:28px !important; height:28px !important; border-radius:8px !important;}
[data-testid="stToggle"] label{min-height:48px; align-items:center;}

/* chips (tap-to-fill examples) */
.st-key-chips{gap:.6rem !important;}
.st-key-chips [data-testid^="stBaseButton"]{justify-content:flex-start !important; text-align:left; height:auto; min-height:58px; padding:12px 16px 12px 46px !important;
  background:rgba(255,255,255,.9) !important; border:2px dashed #7cc2b4 !important; color:var(--ink) !important; font-weight:400 !important; position:relative;}
.st-key-chips [data-testid^="stBaseButton"]::before{content:""; position:absolute; left:16px; top:50%; width:18px; height:18px; margin-top:-9px; border-radius:50%;
  background:radial-gradient(circle at 35% 35%,var(--gold2),var(--gold)); box-shadow:0 0 0 4px rgba(244,180,0,.2);}
.st-key-chips [data-testid^="stBaseButton"]:hover{border-style:solid !important; border-color:var(--teal2) !important; background:#fff !important;}
.st-key-chips [data-testid^="stBaseButton"] p{text-align:left; font-weight:400 !important;}
.st-key-chips [data-testid="stMarkdownContainer"]{width:100%; text-align:left;}

/* segmented controls (big pills) */
[data-testid="stButtonGroup"]{gap:.6rem; flex-wrap:wrap;}
[data-testid="stButtonGroup"] button{min-height:56px !important; padding:10px 18px !important; border-radius:16px !important; border:2px solid var(--line) !important;
  background:#fff !important; color:var(--ink) !important; font:700 17px/1.25 var(--body) !important; flex:1 1 120px; height:auto; white-space:normal;}
[data-testid="stButtonGroup"] button p, [data-testid="stButtonGroup"] button [data-testid="stMarkdownContainer"]{white-space:normal !important; overflow:visible !important; text-overflow:clip !important;}
[data-testid="stButtonGroup"] button p{font:inherit !important;}
[data-testid="stButtonGroup"] button[data-testid*="Active"], [data-testid="stButtonGroup"] button[aria-checked="true"], [data-testid="stButtonGroup"] button[kind*="Active"]{
  background:linear-gradient(135deg,var(--teal),var(--teal2)) !important; color:#fff !important; border-color:var(--teal) !important; box-shadow:0 8px 18px rgba(13,92,83,.25);}
.st-key-topbar [data-testid="stButtonGroup"] button{min-height:46px !important; padding:6px 14px !important; font-size:16px !important; flex:1 1 auto; border-radius:14px !important;}

/* ---------- cards ---------- */
[class*="st-key-card_"]{background:rgba(255,255,255,.82); border:1px solid rgba(255,255,255,.95); border-radius:24px; padding:20px !important;
  box-shadow:var(--shadow); backdrop-filter:blur(10px);}
[class*="st-key-row_"]{background:#fff; border:1px solid var(--line); border-left:7px solid var(--teal2); border-radius:18px; padding:16px 16px 14px !important; box-shadow:0 8px 22px rgba(13,92,83,.08);}
[class*="st-key-row_need"]{border-left-color:var(--gold); background:linear-gradient(180deg,#fffdf1,#fff);}
.row-h{display:flex; justify-content:space-between; align-items:flex-start; gap:10px; margin-bottom:2px;}
.row-h .q{font-weight:700; font-size:18.5px; line-height:1.35;}
.tag{flex:none; font:700 12.5px var(--body); padding:4px 11px; border-radius:999px; background:var(--mint); color:var(--teal);}
.tag.need{background:var(--gold); color:#2a2000;}
.tag.opt{background:#eef1ef; color:var(--muted);}
.said{padding:13px 15px; background:var(--mint2); border:1px solid var(--line); border-radius:14px; font-size:17.5px; overflow-wrap:anywhere;}
.err{color:var(--danger); font-weight:700;}
.facts{display:grid; grid-template-columns:1fr 1fr; gap:10px;}
@media (max-width:520px){.facts{grid-template-columns:1fr;}}
.fact{display:flex; flex-direction:column; gap:2px; padding:10px 14px; border-radius:14px; background:var(--mint2); border:1px solid var(--line);}
.fact .k{font-size:13.5px; color:var(--muted); font-weight:700;}
.fact .v{font-weight:700; font-size:17px;}
.fact .v.no{color:var(--danger);} .fact .v.none{color:var(--muted); font-weight:400;} .fact .v.yes{color:var(--ok);}
.pill{display:inline-block; font:700 13.5px var(--body); padding:4px 13px; border-radius:999px; background:var(--goldsoft); border:1px solid var(--gold);}
.pill.done{background:#e3f4ea; border-color:#9fd3b4; color:var(--ok);}
.src{display:flex; justify-content:space-between; align-items:center; gap:10px; padding:12px 16px; margin-top:8px; border-radius:14px; text-decoration:none;
  background:#fff; border:1px solid var(--line); color:var(--teal); font-weight:700; font-size:16px; transition:transform .15s, box-shadow .2s;}
.src:hover{transform:translateX(4px); box-shadow:0 8px 18px rgba(13,92,83,.12);}
.src b{font-weight:700;}

/* ---------- poster (hero) ---------- */
.poster{position:relative; overflow:hidden; border-radius:32px; padding:34px 24px 28px; color:#fff; text-align:center;
  background:linear-gradient(140deg,#0a463f 0%,#0d5c53 45%,#13866f 100%); box-shadow:0 26px 54px rgba(13,92,83,.38);}
.poster::before{content:""; position:absolute; inset:-60%; background:conic-gradient(from 0deg,transparent 0 70%,rgba(255,214,90,.16) 80%,transparent 90%); }
.poster::after{content:""; position:absolute; inset:0; background:radial-gradient(circle at 80% 8%,rgba(255,211,92,.28),transparent 42%),
  radial-gradient(circle at 10% 100%,rgba(255,255,255,.12),transparent 40%); pointer-events:none;}
.poster > *{position:relative; z-index:1;}
.poster .kicker{display:inline-block; font:700 13px var(--body); letter-spacing:.16em; text-transform:uppercase; padding:6px 14px; border-radius:999px;
  background:rgba(255,255,255,.14); border:1px solid rgba(255,255,255,.28);}
.poster h1{font:800 clamp(30px,7.4vw,42px)/1.1 var(--display) !important; color:#fff !important; margin:14px 0 10px; text-shadow:0 4px 18px rgba(0,0,0,.18);}
.poster h1 em{font-style:normal; background:linear-gradient(90deg,var(--gold2),#fff); -webkit-background-clip:text; background-clip:text; color:transparent;}
.poster .hi{font:600 21px/1.45 var(--body); color:#e6f7f1; margin:0 0 6px;}
.shopfront{position:relative; container-type:inline-size; width:min(260px,74%); aspect-ratio:260/168; margin:12px auto 4px; background:var(--shop) center/100% 100% no-repeat;}
.shopfront .shop-sign{position:absolute; left:50.8%; top:45.2%; width:28.5%; height:15.5%; display:grid; place-items:center; background:#fffdf6; border-radius:2.7cqw;
  font:800 6.4cqw/1 var(--display); color:var(--teal); box-shadow:0 1.5cqw 3cqw rgba(0,0,0,.2); transform-origin:50% -4cqw;}
.shopfront .shop-sign::before,.shopfront .shop-sign::after{content:""; position:absolute; bottom:100%; width:.8cqw; height:3.2cqw; background:#fff;}
.shopfront .shop-sign::before{left:20%;} .shopfront .shop-sign::after{right:20%;}
.shopfront .pack{position:absolute; border-radius:1.2cqw;}
.qrbox{position:relative; width:168px; height:168px; margin:14px auto 6px; padding:14px; border-radius:22px; background:#fff; box-shadow:0 16px 34px rgba(0,0,0,.28);}
.qrbox .dots{position:absolute; inset:14px; background:var(--qr) center/100% 100% no-repeat; image-rendering:pixelated;}
.qrbox .corner{position:absolute; width:26px; height:26px; border:4px solid var(--gold);}
.qrbox .c1{top:6px;left:6px;border-right:0;border-bottom:0;border-top-left-radius:12px;}
.qrbox .c2{top:6px;right:6px;border-left:0;border-bottom:0;border-top-right-radius:12px;}
.qrbox .c3{bottom:6px;left:6px;border-right:0;border-top:0;border-bottom-left-radius:12px;}
.qrbox .c4{bottom:6px;right:6px;border-left:0;border-top:0;border-bottom-right-radius:12px;}
.qrbox .label{position:absolute; inset:0; display:grid; place-items:center;}
.qrbox .label b{background:var(--teal); color:#fff; font:800 26px var(--display); letter-spacing:.14em; padding:2px 16px 0 20px; border-radius:12px; box-shadow:0 6px 16px rgba(0,0,0,.3);}
.qrbox .scan{position:absolute; left:10px; right:10px; top:12px; height:4px; border-radius:4px; background:linear-gradient(90deg,transparent,var(--gold),transparent); box-shadow:0 0 18px 4px rgba(244,180,0,.7);}
.poster .team{font-size:13.5px; opacity:.85; margin-top:10px;}

/* ---------- result ---------- */
.result{position:relative; overflow:hidden; border-radius:28px; padding:26px 22px; background:linear-gradient(150deg,#ffffff 0%,#effaf6 100%);
  border:2px solid var(--teal2); box-shadow:var(--shadow);}
.result::before{content:""; position:absolute; right:-70px; top:-70px; width:220px; height:220px; border-radius:50%;
  background:radial-gradient(circle,rgba(244,180,0,.35),transparent 65%);}
.result > *{position:relative;}
.check-badge{position:relative; width:68px; height:68px; margin-bottom:8px; border-radius:50%; background:var(--mint); border:3px solid var(--teal2);}
.check-badge i{position:absolute; left:23px; top:11px; width:17px; height:30px; border:solid var(--teal); border-width:0 6px 6px 0; border-radius:2px; transform:rotate(45deg);}
.eyebrow{font:700 13px var(--body); letter-spacing:.14em; text-transform:uppercase; color:var(--muted); margin:0;}
.tier{font:800 clamp(30px,7vw,40px)/1.1 var(--display) !important; color:var(--teal) !important; margin:4px 0 8px;}
.fee-wrap{display:flex; align-items:baseline; gap:8px; flex-wrap:wrap; margin-bottom:6px;}
.fee-num{display:inline-grid; font:800 52px/1 var(--display); color:var(--ink);}
.fee-num > *{grid-area:1/1;}
.fee-wrap .per{font:700 20px var(--body); color:var(--muted);}
.sentence{font-size:19px; line-height:1.55; margin:6px 0 0; padding:14px 16px; border-radius:16px; background:rgba(255,255,255,.8); border:1px solid var(--line);}
.fee-count{display:none;}
.alert{display:flex; gap:14px; align-items:flex-start; padding:18px; border-radius:22px; background:var(--dangersoft); border:2px solid var(--danger); box-shadow:0 12px 28px rgba(192,57,43,.2);}
.alert .ico{flex:none; width:46px; height:46px; background:var(--ico-warn) center/contain no-repeat;}
.alert strong{display:block; font:800 22px var(--display); color:var(--danger); margin-bottom:2px;}
.info{padding:16px 18px; border-radius:18px; background:var(--goldsoft); border:2px solid var(--gold); font-weight:700;}
.meta{display:flex; flex-wrap:wrap; gap:10px; align-items:center;}
.meta .pill{font-size:14.5px;}
.kv{display:grid; grid-template-columns:auto 1fr; gap:6px 16px; font-size:17px;}
.kv dt{color:var(--muted);} .kv dd{margin:0; font-weight:700;}
.paper{position:relative; background:#fff; border-radius:6px 6px 18px 18px; padding:30px 22px 22px; box-shadow:var(--shadow); border:1px solid var(--line);}
.paper::before{content:""; position:absolute; left:0; right:0; top:0; height:14px; background:radial-gradient(circle at 10px 0,var(--mint2) 7px,transparent 8px) 0 0/20px 14px repeat-x;}
.paper h3{font-size:21px !important; margin:0 0 6px;}
.wrong-box{background:#fff; border:2px solid var(--danger); border-radius:20px; padding:16px;}
.wrong-box h3{font-size:22px !important; margin:0 0 4px; color:var(--danger) !important;}

/* ---------- handoff / helpdesk ---------- */
.helper{display:flex; gap:18px; align-items:center; padding:22px; border-radius:26px; background:linear-gradient(140deg,#ffffff,#eefaf6); border:2px solid var(--teal2); box-shadow:var(--shadow);}
.helper .avatar{flex:none; position:relative; width:78px; height:78px; border-radius:50%; background:linear-gradient(135deg,var(--teal),var(--teal2)); display:grid; place-items:center;}
.helper .avatar .ico{width:44px; height:44px; background:var(--ico-person) center/contain no-repeat;}
.helper .avatar::before,.helper .avatar::after{content:""; position:absolute; inset:0; border-radius:50%; border:3px solid var(--teal2); opacity:0;}
.helper h2{font:800 clamp(22px,5.4vw,28px)/1.25 var(--display) !important; margin:0;}
.case-no{font:800 38px var(--display); letter-spacing:.06em; color:var(--teal); background:linear-gradient(90deg,var(--teal),var(--teal2),var(--gold),var(--teal2),var(--teal)); background-size:250% 100%;
  -webkit-background-clip:text; background-clip:text; color:transparent;}
.stats{display:grid; grid-template-columns:1fr 1fr; gap:12px;}
.stat{padding:16px; border-radius:20px; background:#fff; border:1px solid var(--line); box-shadow:0 8px 22px rgba(13,92,83,.08);}
.stat b{display:block; font:800 38px var(--display); color:var(--teal);}
.stat span{color:var(--muted); font-weight:700;}
.stat.open b{color:#b27d00;}
[class*="st-key-case_"]{background:#fff; border:1px solid var(--line); border-radius:22px; padding:18px !important; box-shadow:var(--shadow);}
[class*="st-key-case_res"]{background:#f4fbf7;}
.case-h{display:flex; justify-content:space-between; align-items:center; gap:10px;}
.case-h h3{font-size:22px !important; margin:0;}

/* ---------- coming later ---------- */
.later-card{position:relative; overflow:hidden; padding:20px; border-radius:24px; background:rgba(255,255,255,.86); border:1px solid #fff; box-shadow:var(--shadow);}
.later-card h3{font-size:22px !important; margin:0 0 8px;}
.ribbon{display:inline-block; font:700 12.5px var(--body); padding:4px 12px; border-radius:999px; background:var(--gold); color:#2a2000; letter-spacing:.03em;}
.later-h{display:flex; justify-content:space-between; align-items:flex-start; gap:10px;}
.chat{display:grid; gap:8px; padding:14px; border-radius:18px; background:linear-gradient(180deg,#e8f3ee,#f3faf7); margin:10px 0;}
.bubble{max-width:84%; padding:10px 14px; border-radius:16px; font-size:16.5px; line-height:1.4;}
.bubble.me{justify-self:end; background:var(--teal); color:#fff; border-bottom-right-radius:4px;}
.bubble.bot{justify-self:start; background:#fff; border:1px solid var(--line); border-bottom-left-radius:4px;}
.typing{justify-self:start; display:none; gap:5px; padding:12px 14px; background:#fff; border:1px solid var(--line); border-radius:16px;}
.typing i{width:8px; height:8px; border-radius:50%; background:var(--teal2); display:block;}
.eq{display:flex; align-items:flex-end; gap:5px; height:40px; margin:8px 0;}
.eq i{width:7px; height:100%; border-radius:4px; background:linear-gradient(180deg,var(--gold),var(--teal2)); display:block; transform:scaleY(.5); transform-origin:bottom;}
.switch{display:inline-flex; align-items:center; gap:10px; opacity:.65; font-weight:700;}
.switch i{width:54px; height:30px; border-radius:999px; background:#cfdcd6; position:relative; display:inline-block;}
.switch i::after{content:""; position:absolute; top:3px; left:3px; width:24px; height:24px; border-radius:50%; background:#fff; box-shadow:0 2px 4px rgba(0,0,0,.2);}
.bell{display:inline-block; width:24px; height:24px; vertical-align:-5px; margin-right:6px; background:var(--ico-bell) center/contain no-repeat; transform-origin:50% 8%;}
.footer{margin:26px 0 0; text-align:center; font-size:13.5px; color:var(--muted);}


/* ---------- language step ---------- */
.lang-hero{position:relative; padding:26px 20px 20px; border-radius:28px; text-align:center; background:linear-gradient(145deg,#ffffff,#eefaf6); border:1px solid #fff; box-shadow:var(--shadow); overflow:hidden;}
.lang-hero h2{font:800 clamp(24px,6vw,30px)/1.25 var(--display) !important; margin:6px 0 2px;}
.lang-hero .sub{font-size:15.5px; color:var(--muted); margin:8px 0 0;}
.bubbles{display:flex; justify-content:center; gap:14px; margin-bottom:6px;}
.bubbles span{display:inline-block; padding:10px 18px; border-radius:20px 20px 20px 6px; font:700 22px var(--display); color:#fff; background:linear-gradient(135deg,var(--teal),var(--teal2)); box-shadow:0 10px 22px rgba(13,92,83,.25);}
.bubbles span + span{border-radius:20px 20px 6px 20px; color:#2a2000; background:linear-gradient(135deg,var(--gold2),var(--gold)); box-shadow:0 10px 22px rgba(244,180,0,.35);}
.st-key-lang_cards [data-testid^="stBaseButton"]{min-height:92px; font:800 28px/1.15 var(--display) !important; border-radius:22px !important; white-space:normal;}
.st-key-lang_cards [data-testid="stBaseButton-secondary"]{background:#fff !important; border:3px solid var(--teal) !important;}
.st-key-lang_cards [data-testid="stBaseButton-primary"]{background:linear-gradient(135deg,var(--teal),var(--teal2)) !important;}

/* ---------- voice card ---------- */
[class*="st-key-card_voice"]{background:linear-gradient(150deg,#ffffff,#effaf6); border:2px solid var(--teal2); border-radius:26px; padding:20px !important; box-shadow:var(--shadow);}
.mic-btn{position:relative; display:flex; align-items:center; justify-content:center; gap:14px; width:100%; min-height:78px; border:0; border-radius:22px; cursor:pointer;
  font:800 22px/1.2 var(--display); color:#fff; background:linear-gradient(135deg,var(--teal),var(--teal2)); box-shadow:0 14px 28px rgba(13,92,83,.32); transition:transform .15s ease;}
.mic-btn:hover{transform:translateY(-2px);} .mic-btn:active{transform:scale(.98);}
.mic-btn .mic-ico{flex:none; width:36px; height:36px; background:var(--ico-mic) center/contain no-repeat;}
.mic-btn.on{background:linear-gradient(135deg,#c0392b,#e0584a); box-shadow:0 14px 28px rgba(192,57,43,.35);}
.mic-btn[disabled]{opacity:.5; cursor:not-allowed;}
.mic-msg{margin:10px 2px 0; font-size:16px; color:var(--muted);}
.mic-privacy{margin:8px 2px 0; font-size:13.5px; color:var(--muted);}
.heard{margin-top:12px; padding:12px 14px; border-radius:16px; background:var(--goldsoft); border:2px solid var(--gold); font-size:17px; overflow-wrap:anywhere;}
.heard b{display:block; font-size:13px; letter-spacing:.1em; text-transform:uppercase; color:#7a5a00;}
.st-key-voice_in{position:absolute !important; width:1px !important; height:1px !important; overflow:hidden !important; opacity:0 !important; pointer-events:none;}
.or-line{display:flex; align-items:center; gap:12px; margin:6px 0 2px; font:700 16px var(--body); color:var(--muted);}
.or-line::before,.or-line::after{content:""; flex:1; height:2px; border-radius:2px; background:linear-gradient(90deg,transparent,var(--line),transparent);}

/* ---------- guided questions ---------- */
.progress{display:flex; align-items:center; gap:12px; padding:12px 16px; border-radius:18px; background:rgba(255,255,255,.8); border:1px solid #fff; box-shadow:0 8px 20px rgba(13,92,83,.08); font-weight:700;}
.progress .track{flex:1; height:10px; border-radius:10px; background:#dcebe5; overflow:hidden;}
.progress .fill{height:100%; border-radius:10px; background:linear-gradient(90deg,var(--gold),var(--teal2)); transition:width .5s cubic-bezier(.2,.8,.2,1);}
[class*="st-key-card_q_"]{background:rgba(255,255,255,.88); border:2px solid var(--line); border-radius:22px; padding:16px !important; box-shadow:0 8px 22px rgba(13,92,83,.07); transition:border-color .25s, box-shadow .25s;}
[class*="st-key-card_q_ok_"]{border-color:#7fcaa5; background:linear-gradient(180deg,#f3fbf6,#fff);}
.q-head{display:flex; gap:12px; align-items:flex-start; margin-bottom:6px;}
.q-num{flex:none; width:34px; height:34px; border-radius:50%; display:grid; place-items:center; font:800 17px var(--display); background:var(--gold); color:#2a2000;}
.q-num.ok{background:var(--ok); color:#fff;}
.q-text{font-weight:700; font-size:19px; line-height:1.35; padding-top:3px;}
[data-baseweb="select"] > div{min-height:60px !important; border-radius:16px !important; border:2px solid var(--line) !important; background:#fff !important; font-size:18px !important; cursor:pointer;}
[data-baseweb="select"] > div:hover{border-color:var(--teal2) !important;}
[data-baseweb="select"] input{caret-color:transparent; pointer-events:none;}
[data-baseweb="select"] [data-testid="stSelectboxVirtualDropdown"], [data-baseweb="select"] div[value]{font-size:18px;}
ul[role="listbox"] li{min-height:54px; font:400 18px/1.35 var(--body) !important; white-space:normal;}
[data-testid="stExpander"] details{border-radius:18px !important; border:2px dashed #7cc2b4 !important; background:rgba(255,255,255,.7);}
[data-testid="stExpander"] summary{min-height:56px; font-weight:700; font-size:18px;}

/* Streamlit 1.69 selectbox (react-aria) */
[data-testid="stSelectbox"] [role="group"]{min-height:60px; border-radius:16px; border:2px solid var(--line); background:#fff; cursor:pointer;}
[data-testid="stSelectbox"] [role="group"]:hover{border-color:var(--teal2);}
[data-testid="stSelectbox"] input{font-size:17px !important; text-overflow:ellipsis; min-height:56px; cursor:pointer; caret-color:transparent;}
[data-testid="stSelectbox"] button{min-width:48px; min-height:48px;}
[role="listbox"] [role="option"]{min-height:56px; padding-block:8px; overflow:visible; text-overflow:clip; display:flex; align-items:center; font-size:18px !important; line-height:1.35; white-space:normal;}

/* ======================= MOTION ======================= */
@media (prefers-reduced-motion: no-preference){
  @property --n{syntax:'<integer>'; inherits:false; initial-value:0;}
  @keyframes rise{from{opacity:0; transform:translateY(18px) scale(.985);} to{opacity:1; transform:none;}}
  @keyframes drift{from{transform:translate(0,0) scale(1);} to{transform:translate(40px,-30px) scale(1.18);}}
  @keyframes shimmer{to{transform:translateX(120%);}}
  @keyframes spin-slow{to{transform:rotate(360deg);}}
  @keyframes swing{0%,100%{transform:rotate(-6deg);} 50%{transform:rotate(6deg);}}
  @keyframes bob{0%,100%{transform:translateY(0);} 50%{transform:translateY(-4px);}}
  @keyframes scan{0%{top:12px; opacity:0;} 10%{opacity:1;} 90%{opacity:1;} 100%{top:calc(100% - 16px); opacity:0;}}
  @keyframes glow{0%,100%{box-shadow:0 12px 26px rgba(244,180,0,.4);} 50%{box-shadow:0 14px 40px rgba(244,180,0,.75);}}
  @keyframes pulse-ring{0%{transform:scale(1); opacity:.7;} 100%{transform:scale(1.7); opacity:0;}}
  @keyframes draw{to{stroke-dashoffset:0;}}
  @keyframes pop{from{opacity:0; transform:scale(.6);} 60%{transform:scale(1.12);} to{opacity:1; transform:scale(1);}}
  @keyframes countup{from{--n:0;} to{--n:var(--target);}}
  @keyframes fadeout{to{opacity:0;}}
  @keyframes fadein{from{opacity:0; transform:translateY(6px);} to{opacity:1; transform:none;}}
  @keyframes need-glow{0%,100%{box-shadow:0 8px 22px rgba(13,92,83,.08);} 50%{box-shadow:0 0 0 5px rgba(244,180,0,.28),0 8px 22px rgba(13,92,83,.08);}}
  @keyframes shake{0%,100%{transform:none;} 15%{transform:translateX(-7px);} 30%{transform:translateX(6px);} 45%{transform:translateX(-4px);} 60%{transform:translateX(3px);}}
  @keyframes alert-pulse{0%,100%{box-shadow:0 12px 28px rgba(192,57,43,.2);} 50%{box-shadow:0 0 0 7px rgba(192,57,43,.18),0 12px 28px rgba(192,57,43,.28);}}
  @keyframes flow{to{background-position:-250% 0;}}
  @keyframes bounce-dot{0%,80%,100%{transform:translateY(0);} 40%{transform:translateY(-6px);}}
  @keyframes eq{0%,100%{transform:scaleY(.25);} 50%{transform:scaleY(1);}}
  @keyframes ring-bell{0%,100%{transform:rotate(0);} 10%{transform:rotate(14deg);} 20%{transform:rotate(-12deg);} 30%{transform:rotate(9deg);} 40%{transform:rotate(-6deg);} 50%{transform:rotate(0);}}
  @keyframes appear{to{opacity:1; transform:none;}}
  @keyframes showtyping{to{display:flex;}}
  @keyframes dash-in{from{stroke-dashoffset:100;} to{stroke-dashoffset:0;}}
  @keyframes bubble-float{0%,100%{transform:translateY(0);} 50%{transform:translateY(-7px);}}
  @keyframes mic-ring{0%{box-shadow:0 0 0 0 rgba(224,88,74,.55),0 14px 28px rgba(192,57,43,.35);} 100%{box-shadow:0 0 0 22px rgba(224,88,74,0),0 14px 28px rgba(192,57,43,.35);}}
  @keyframes mic-idle{0%,100%{transform:scale(1);} 50%{transform:scale(1.04);}}
  .bubbles span{animation:bubble-float 3s ease-in-out infinite;} .bubbles span + span{animation-delay:.9s;}
  .mic-btn:not(.on) .mic-ico{animation:mic-idle 2.2s ease-in-out infinite;}
  .mic-btn.on{animation:mic-ring 1.3s ease-out infinite;}
  .q-num.ok{animation:pop .45s both;}


  [data-testid="stMainBlockContainer"] [data-testid="stElementContainer"]{animation:rise .6s cubic-bezier(.2,.8,.2,1) both;}
  [data-testid="stMainBlockContainer"] [data-testid="stElementContainer"]:nth-child(2){animation-delay:.05s;}
  [data-testid="stMainBlockContainer"] [data-testid="stElementContainer"]:nth-child(3){animation-delay:.1s;}
  [data-testid="stMainBlockContainer"] [data-testid="stElementContainer"]:nth-child(4){animation-delay:.15s;}
  [data-testid="stMainBlockContainer"] [data-testid="stElementContainer"]:nth-child(5){animation-delay:.2s;}
  [data-testid="stMainBlockContainer"] [data-testid="stElementContainer"]:nth-child(6){animation-delay:.25s;}
  [data-testid="stMainBlockContainer"] [data-testid="stElementContainer"]:nth-child(n+7){animation-delay:.3s;}
  [data-testid="stMainBlockContainer"] [data-testid="stElementContainer"]:has(.bg-blobs, .strip){animation:none;}

  .bg-blobs .b1{animation:drift 16s ease-in-out infinite alternate;}
  .bg-blobs .b2{animation:drift 20s ease-in-out infinite alternate-reverse;}
  .bg-blobs .b3{animation:drift 24s ease-in-out infinite alternate;}
  .strip::after{animation:shimmer 5.5s ease-in-out infinite;}
  .poster::before{animation:spin-slow 26s linear infinite;}
  .poster h1 span{display:inline-block; opacity:0; animation:fadein .6s cubic-bezier(.2,.8,.2,1) forwards;}
  .shopfront .shop-sign{animation:swing 3.4s ease-in-out infinite;}
  .pack{animation:bob 2.6s ease-in-out infinite;}
  .pack.p2{animation-delay:.4s;} .pack.p3{animation-delay:.8s;} .pack.p4{animation-delay:1.2s;}
  .qrbox .scan{animation:scan 2.6s ease-in-out infinite;}
  .qrbox .label b{animation:pop .7s .5s both;}
  .st-key-cta_scan [data-testid^="stBaseButton"]{animation:glow 2.2s ease-in-out infinite;}
  .step.active i::after{content:""; position:absolute; inset:-5px; border-radius:50%; border:2px solid var(--gold); animation:pulse-ring 1.8s ease-out infinite;}
  .bar.done::after{animation:rise .8s ease both;}
  [class*="st-key-row_need"]{animation:need-glow 2.6s ease-in-out infinite;}
  @keyframes tick-in{from{clip-path:inset(0 100% 100% 0);} to{clip-path:inset(0 0 0 0);}}
  .check-badge i{animation:tick-in .45s .5s ease-out both;}
  .check-badge{animation:pop .6s both;}
  .tier{animation:fadein .6s .2s both;}
  .fee-count{display:inline; counter-reset:num var(--n); animation:countup 1.3s .25s cubic-bezier(.2,.7,.2,1) both, fadeout .2s 1.55s forwards;}
  .fee-count::after{content:counter(num);}
  .fee-final{opacity:0; animation:fadein .3s 1.5s forwards;}
  .sentence{animation:fadein .7s .6s both;}
  .alert{animation:shake .7s .2s both, alert-pulse 2.2s 1s ease-in-out infinite;}
  .alert .ico{animation:pop .5s .45s both;}
  .helper .avatar::before{animation:pulse-ring 2.2s ease-out infinite;}
  .helper .avatar::after{animation:pulse-ring 2.2s 1.1s ease-out infinite;}
  .case-no{animation:flow 6s linear infinite;}
  .stat b{counter-reset:num var(--n); animation:countup 1s .2s ease-out both;}
  .stat b::after{content:counter(num);}
  .stat b .raw{display:none;}
  .bubble{opacity:0; transform:translateY(8px) scale(.96); animation:appear .45s calc(var(--i) * 1.1s + .3s) forwards;}
  .typing{animation:showtyping 0s 4.9s forwards;}
  .typing i{animation:bounce-dot 1.2s ease-in-out infinite;}
  .typing i:nth-child(2){animation-delay:.15s;} .typing i:nth-child(3){animation-delay:.3s;}
  .eq i{animation:eq 1s ease-in-out infinite;}
  .eq i:nth-child(2){animation-delay:.12s;} .eq i:nth-child(3){animation-delay:.24s;} .eq i:nth-child(4){animation-delay:.36s;} .eq i:nth-child(5){animation-delay:.48s;} .eq i:nth-child(6){animation-delay:.6s;}
  .bell{animation:ring-bell 2.8s ease-in-out infinite;}
  .later-card{transition:transform .25s ease, box-shadow .25s ease;}
  .later-card:hover{transform:translateY(-4px); box-shadow:0 22px 44px rgba(13,92,83,.18);}
  .fact{transition:transform .2s ease;} .fact:hover{transform:translateY(-2px);}
}
/* at rest, stat numbers and counters show the real value */
.stat b .raw{display:inline;}
@media (prefers-reduced-motion: no-preference){ .stat b .raw{display:none;} }
</style>
"""

BLOBS = '<div class="bg-blobs"><span class="b1"></span><span class="b2"></span><span class="b3"></span></div>'

STRIP = '<div class="strip" role="note">Student concept. Not an official FSSAI product. Demo data.</div>'


from urllib.parse import quote


def _uri(svg: str) -> str:
    return 'url("data:image/svg+xml,' + quote(svg.strip(), safe="/:=") + '")'


SHOP_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 168">
<defs><linearGradient id="a" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#ffd35c"/><stop offset="1" stop-color="#f4b400"/></linearGradient></defs>
<rect x="30" y="64" width="200" height="94" rx="8" fill="#ffffff" fill-opacity=".14" stroke="#ffffff" stroke-opacity=".55" stroke-width="2"/>
<rect x="30" y="30" width="200" height="36" fill="url(#a)"/>
<rect x="58" y="30" width="28" height="36" fill="#fffdf6"/><rect x="114" y="30" width="28" height="36" fill="#fffdf6"/><rect x="170" y="30" width="28" height="36" fill="#fffdf6"/>
<g fill="url(#a)"><circle cx="44" cy="66" r="14"/><circle cx="100" cy="66" r="14"/><circle cx="156" cy="66" r="14"/><circle cx="212" cy="66" r="14"/></g>
<g fill="#fffdf6"><circle cx="72" cy="66" r="14"/><circle cx="128" cy="66" r="14"/><circle cx="184" cy="66" r="14"/></g>
<rect x="22" y="22" width="216" height="12" rx="6" fill="#0a463f" stroke="#ffffff" stroke-opacity=".5"/>
<rect x="50" y="96" width="90" height="48" rx="6" fill="#ffffff" fill-opacity=".1" stroke="#ffffff" stroke-opacity=".55" stroke-width="2"/>
<line x1="50" y1="120" x2="140" y2="120" stroke="#ffffff" stroke-opacity=".5" stroke-width="2"/>
<rect x="158" y="92" width="52" height="66" rx="6" fill="#0a463f" fill-opacity=".7" stroke="#ffffff" stroke-opacity=".55" stroke-width="2"/>
<circle cx="200" cy="128" r="3.5" fill="#ffd35c"/></svg>"""

WARN_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><path d="M24 4 L46 42 H2 Z" fill="#fff" stroke="#c0392b" stroke-width="3" stroke-linejoin="round"/>
<rect x="22" y="17" width="4" height="13" rx="2" fill="#c0392b"/><circle cx="24" cy="35" r="2.6" fill="#c0392b"/></svg>"""

PERSON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7"/></svg>"""

MIC_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<rect x="9" y="3" width="6" height="12" rx="3"/><path d="M5 11a7 7 0 0 0 14 0"/><path d="M12 18v3"/></svg>"""

BELL_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#0d5c53" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/></svg>"""


def _qr_svg() -> str:
    bits = [
        "000000000010100100101", "000000000011010011010", "000000000001101100101", "000000000010010110010",
        "000000000001011001101", "000000000011100010110", "000000000000101101001", "000000000011010010110",
        "000000000001101001011", "101010010110010111010", "010110101001101001101", "110001011010110100011",
        "001101010110011010110", "101010100101101011001", "000000000011010100110", "000000000001101011001",
        "000000000010011010110", "000000000001100101011", "000000000010101010100", "000000000001010101011",
        "000000000010101100101",
    ]
    cells = "".join(f'<rect x="{x}" y="{y}" width="1" height="1"/>' for y, r in enumerate(bits) for x, b in enumerate(r) if b == "1")

    def finder(x, y):
        return (f'<rect x="{x}" y="{y}" width="7" height="7" fill="#0c2f2c"/><rect x="{x + 1}" y="{y + 1}" width="5" height="5" fill="#fff"/>'
                f'<rect x="{x + 2}" y="{y + 2}" width="3" height="3" fill="#0c2f2c"/>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 21 21" shape-rendering="crispEdges"><g fill="#0c2f2c">' + cells + "</g>"
            + finder(0, 0) + finder(14, 0) + finder(0, 14) + "</svg>")


def build_css() -> str:
    """CSS plus the icons that Streamlit's HTML sanitiser would strip as inline SVG: they are CSS backgrounds here."""
    extra = (":root{--shop:" + _uri(SHOP_SVG) + ";--qr:" + _uri(_qr_svg()) + ";--ico-warn:" + _uri(WARN_SVG)
             + ";--ico-person:" + _uri(PERSON_SVG) + ";--ico-bell:" + _uri(BELL_SVG) + ";--ico-mic:" + _uri(MIC_SVG) + ";}")
    return CSS.replace("</style>", extra + "\n</style>")


def shopfront_html() -> str:
    def pack(x, y, w, h, color, n):
        return (f'<i class="pack p{n}" style="left:{x / 2.6:.2f}%;top:{y / 1.68:.2f}%;width:{w / 2.6:.2f}%;height:{h / 1.68:.2f}%;background:{color}"></i>')
    packs = "".join([
        pack(58, 104, 14, 16, "#ffd35c", 1), pack(78, 108, 14, 12, "#fffdf6", 2), pack(98, 102, 14, 18, "#7fe0c6", 3),
        pack(118, 106, 14, 14, "#ffb3a1", 4), pack(62, 127, 16, 13, "#fffdf6", 2), pack(88, 126, 16, 14, "#ffd35c", 4),
        pack(114, 128, 16, 12, "#7fe0c6", 1)])
    return f'<div class="shopfront" role="img" aria-label="Illustration of a small shop">{packs}<div class="shop-sign">दुकान</div></div>'
