# Dukaan Dost (Streamlit website)

Student concept. Not an official FSSAI product. Demo data.

Team Glitch, BIT Mesra. Case: "One Window, Many Services", ProdExpo 6.0, IIM Calcutta.

A food shop owner describes the shop in Hindi or English, confirms what the helper understood,
and sees the registration type, yearly fee and next step, or is handed to a person.
AI understanding is simulated with simple keyword rules. No backend, no API keys, no stored personal data.

## Run it

```bash
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open http://localhost:8501. Page fonts load from Google Fonts, so the first view needs internet.

## Deploy free on Streamlit Community Cloud

1. Push this folder to a GitHub repository (the `.venv` folder is ignored).
2. Go to share.streamlit.io, choose "Create app", pick the repo, set the main file to `app.py`, and deploy.
3. Share the `*.streamlit.app` link for the competition.

## Files

| File | What it holds |
|---|---|
| `app.py` | Screens, navigation, session state |
| `engine.py` | `RULES` (version, source, fee table), keyword understanding, decision order |
| `i18n.py` | Hindi and English wording (PRD section 10 text as given) |
| `styles.py` | All CSS, animations and decorative icons |
| `tests/` | PRD section 11 tests and a click-through of the recovery demo |

Run the tests with `pytest -q`.

## Notes

- The first example chip deliberately misreads "snacks" as packaged snacks. It drives the recovery demo:
  Confirm, Basic Registration, **This is wrong**, tick "We also fry snacks", Handoff, Helpdesk view.
- Helpdesk cases live in the visitor's browser session only. Two visitors do not see each other's cases.
- Animations respect the browser's "reduce motion" setting. The page is complete without them.
- Rules, fees and source links are copied from the PRD and are not independently verified. Check them before presenting.


## Flow and voice input

1. **Scan** the poster, then **choose a language** (Hindi or English). It can be changed later from the top bar.
2. **Tell us**: answer a few dropdown questions by tapping, or press **Tap and speak** and say it in your own words. The spoken answer fills the dropdowns, and the owner checks them.
3. A typing box and four examples are tucked into "Prefer to type, or try an example?".
4. Confirm, Answer, Help as before.

Voice uses the browser's built-in speech recognition (Chrome or Edge, microphone permission, `localhost` or HTTPS). Those browsers send the audio to their vendor's speech service to turn it into text, so the app tells users not to say personal details. Firefox has no speech recognition, so the button is disabled there and the dropdowns still work. This was tested with a mocked microphone, not a real one.
