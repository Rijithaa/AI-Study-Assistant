# Test Cases

These are reproducible checks for the AI Study Assistant. Results below should
only be changed after performing the corresponding test in an environment with
the required setup.

| ID | Scenario | Steps | Expected result | Result |
| --- | --- | --- | --- | --- |
| TC-01 | Explain a topic | Select **Explain Topic**, enter `photosynthesis`, and click **Generate** with a valid API key and internet access. | A clear explanation appears under the Explain Topic heading. | Blocked: a live Gemini API probe using the configured key and `gemini-4-neon` returned HTTP 429 `RESOURCE_EXHAUSTED`; free-tier quota metrics for that model reported limit 0. No generated study response was received. |
| TC-02 | Generate a quiz | Select **Generate Quiz**, choose 3 questions, enter `fractions`, and click **Generate** with a valid API key. | Gemini returns three multiple-choice questions and an explained answer key. | Not run: requires a configured Gemini API key and live API request. |
| TC-03 | Blank topic edge case | Leave the topic blank and click **Generate**. | An input validation message appears; no API call is made. | Passed with Streamlit AppTest: blank-topic message appeared. |
| TC-04 | Missing API key | Remove or omit `GEMINI_API_KEY`, enter a topic, and click **Generate**. | The app asks the user to add the key to `.env`; no request is sent. | Passed with Streamlit AppTest: missing-key message appeared for a nonblank topic. |
| TC-05 | Topic length edge case | Enter text longer than 500 characters. | The text area enforces its limit; input beyond the limit is not accepted. | Not run: Streamlit interaction not exercised in this check. |
| TC-06 | Gemini request timeout | Simulate an SDK read timeout after submitting a topic. | A clear timeout message identifies the 60-second limit and exception type. | Passed with Streamlit AppTest using a simulated `ReadTimeout`; no live API call. |
| TC-07 | Network failure | Simulate a connection failure after submitting a topic. | A clear connection error includes the exception detail and retry guidance. | Passed with Streamlit AppTest using a simulated `ConnectError`; no live API call. |

## Checks performed

- Installed dependencies from `requirements.txt` successfully into `.venv`
  using Python 3.14.7.
- Verified imports for Streamlit 1.69.0, Google Gen AI SDK, and `python-dotenv`.
- Compiled `app.py` successfully with Python's `compile` function.
- Checked the explanation, summary, and quiz prompt-building paths.
- Ran Streamlit AppTest successfully for the initial render, TC-03, and TC-04.
- Tested the live Gemini connection with the configured project key and
  `gemini-4-neon`; the API recognized the request but rejected it with HTTP 429
  `RESOURCE_EXHAUSTED` because the free-tier quota metrics for this model
  reported limit 0. See TC-01.
- Simulated authentication, invalid-model, quota, rate-limit, and network
  timeout errors through Streamlit AppTest. Confirmed error types/details are
  displayed and a key echoed by a simulated error is redacted.
- TC-02 and TC-05 were not exercised through the UI. A successful live response
  could not be verified because the configured Gemini quota is unavailable.
- A model-list request confirmed that the alternatives documented in
  `README.md` were listed for the configured key with `generateContent`
  support. This does not confirm their quotas or a successful generation.
- The default and an explicitly configured `MODEL_NAME` were checked with a
  mocked Gemini client; no live generation was made by these configuration
  checks.
- Verified the app passes a 60,000 ms timeout to the SDK and displays clear
  timeout and network messages using simulated exceptions (TC-06 and TC-07).

The configured key reached the Gemini API, but the quota response prevented
verification of a successful generation. Resolve quota or billing availability
for this model, then run TC-01 or TC-02 to verify a live study response.
