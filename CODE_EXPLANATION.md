# Code Explanation

This guide explains every nonblank line in `app.py` in source order. Blank
lines are omitted because they only separate sections for readability.

## Imports and configuration

- **Line 1 — `import os`:** Loads Python's built-in operating-system utilities.
  The app uses `os.getenv` to read the API key from an environment variable.
- **Line 2 — `from pathlib import Path`:** Imports a path helper so the app can
  locate `.env` next to `app.py`, independent of the terminal's current folder.
- **Line 4 — `import streamlit as st`:** Loads Streamlit under the short name
  `st`, used for the interface and status messages.
- **Line 5 — `import httpx2`:** Imports the HTTP library used by the installed
  Google Gen AI SDK. Its exceptions let the app identify network failures.
- **Line 6 — `from dotenv import load_dotenv`:** Imports the helper that loads
  environment variables from `.env`.
- **Line 7 — `from google import genai`:** Imports Google's official Gen AI SDK.
- **Line 8 — `from google.genai import errors, types`:** Imports SDK API error
  types and the `HttpOptions` configuration class.
- **Line 10 — `PROJECT_ROOT = ...`:** Finds the folder containing `app.py`.
- **Line 11 — `load_dotenv(...)`:** Loads the `.env` file from the project
  folder before the app reads `GEMINI_API_KEY`.
- **Lines 13–17 — `SYSTEM_INSTRUCTION`:** Tells Gemini to act as a helpful
  study assistant and answer in clear, simple English.
- **Line 18 — `MODEL_NAME`:** Reads the selected model ID from the `MODEL_NAME`
  environment setting; when unset or blank, it uses `gemini-4-neon`. This value
  is sent in the Gemini request and can be changed in `.env`.
- **Line 19 — `MAX_TOPIC_LENGTH`:** Sets the topic input and validation limit.
- **Line 20 — `REQUEST_TIMEOUT_SECONDS`:** Sets the maximum Gemini request
  duration to 60 seconds.

## Prompt creation

- **Line 23 — `def create_prompt(...)`:** Defines a helper to create a request
  for the selected study feature.
- **Line 24 — The docstring:** Summarizes the helper's purpose.
- **Lines 25–26 — Explanation branch:** Requests a simple-English explanation
  and example for the user's topic.
- **Lines 27–28 — Summary branch:** Requests a short, understandable summary.
- **Lines 29–33 — Quiz branch:** Requests the chosen number of multiple-choice
  questions and an explained answer key.

## API error reporting

- **Line 36 — `def show_api_error(...)`:** Defines the helper that categorizes
  Gemini API errors and shows their original details.
- **Line 37 — The docstring:** States that details are displayed without
  exposing the API key.
- **Line 38 — `status_code`:** Reads the HTTP status code from the SDK error.
- **Line 39 — `api_status`:** Reads Google's API status name when available.
- **Line 40 — `message`:** Gets the original API message, falling back to the
  exception text if needed.
- **Lines 41–42 — Key redaction:** Replaces any API-key text in the message
  before displaying it.
- **Line 44 — `details`:** Makes a lowercase copy for case-insensitive
  classification while preserving the original message for display.
- **Lines 45–46 — Authentication handling:** Classifies HTTP 401 and 403 as
  authentication or permission errors.
- **Lines 47–50 — Model/request handling:** Classifies HTTP 404 and model-related
  HTTP 400 errors as model or request errors.
- **Lines 51–55 — Quota and rate handling:** Classifies HTTP 429 responses.
  Messages identifying exhausted quota, a zero limit, or a daily limit are
  called quota errors; other 429 responses are called rate limits.
- **Lines 56–57 — Other API errors:** Provides a category for API statuses not
  covered above.
- **Lines 59–62 — Error display:** Shows the category, SDK exception type, HTTP
  code, Google API status, and original message. The key has been redacted.

## Streamlit interface

- **Line 65 — `st.set_page_config(...)`:** Sets the browser-tab title and icon.
- **Line 66 — `st.title(...)`:** Displays the application title.
- **Line 67 — `st.write(...)`:** Shows brief instructions.
- **Line 69 — `with st.sidebar:`:** Places the study controls in the sidebar.
- **Line 70 — `st.header(...)`:** Labels that section.
- **Lines 71–74 — `st.selectbox(...)`:** Lets the user choose an explanation,
  summary, or quiz.
- **Line 75 — `question_count = 5`:** Sets the default quiz size.
- **Lines 76–77 — Quiz slider:** Shows a 3-to-10 question control for quiz mode.
- **Lines 79–83 — `st.text_area(...)`:** Provides the topic input, example, and
  maximum character count.
- **Line 84 — `st.caption(...)`:** Displays the input-length limit.

## Validation and Gemini request

- **Line 86 — Generate button condition:** Runs generation code only after the
  button is clicked.
- **Line 87 — `cleaned_topic = topic.strip()`:** Removes surrounding whitespace.
- **Lines 88–89 — Blank-topic validation:** Shows an error for an empty topic.
- **Lines 90–91 — Length validation:** Rejects a topic above the maximum size.
- **Line 92 — The valid-topic `else`:** Continues after topic validation.
- **Line 93 — `os.getenv(...)`:** Reads the Gemini key loaded from the project
  `.env` file or provided through the process environment.
- **Lines 94–95 — Missing-key handling:** Explains how to configure the key and
  avoids making an unauthenticated request.
- **Line 96 — The configured-key `else`:** Continues when a key is available.
- **Line 97 — `create_prompt(...)`:** Builds prompt text for the chosen feature.
- **Line 98 — `try`:** Starts handling errors from the SDK and network request.
- **Lines 99–104 — `genai.Client(...)`:** Initializes Google's SDK client with
  the key and an `HttpOptions` timeout of 60,000 milliseconds. The key is not
  printed or displayed.
- **Line 105 — `st.spinner(...)`:** Displays a loading indicator during the call.
- **Lines 106–110 — `generate_content(...)`:** Sends `MODEL_NAME`, the prompt,
  and the system instruction to Gemini, then stores its response.
- **Lines 111–113 — Successful response:** Checks for returned text and
  displays it under the selected feature.
- **Lines 114–115 — Empty response:** Warns if Gemini returned no text.
- **Lines 116–117 — API exception:** Sends SDK API errors to the classifier;
  their type, HTTP status, and original message are shown.
- **Lines 118–123 — Timeout exception:** Displays the timeout type and message,
  explains the 60-second limit, and redacts any key text.
- **Lines 124–129 — Other network exceptions:** Displays the network error type
  and message, suggests checking the network, and redacts any key text.

## Important API and security notes

`GEMINI_API_KEY` belongs in the local `.env`, which `.gitignore` excludes.
`.env.example` contains only a placeholder. The project-root path is derived
from `app.py`; therefore, launching Streamlit from another working directory
does not change which `.env` is loaded. `genai.Client(api_key=api_key)` passes
the key to the official Google SDK. `HttpOptions.timeout` is specified in
milliseconds; the configured value bounds the request at 60 seconds. With no
explicit timeout, the installed SDK converts the value to `None`, which its
HTTP transport treats as no timeout. `client.models.generate_content(...)`
makes the model request. API errors are classified without suppressing their
message, and key text is redacted before display.
