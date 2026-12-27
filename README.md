# AI Study Assistant

## Project title and problem statement

**AI Study Assistant** is a small web application that uses Google Gemini to
explain a topic, summarize it, or create a practice quiz. Learners can find it
difficult to turn a large or unfamiliar topic into approachable study material.
This project provides three simple ways to get started.

## Purpose and target users

The project is intended for students and other learners who want a quick,
plain-language starting point for studying. It is also designed as a small,
beginner-friendly demonstration of a Python application connected to a
generative AI API.

## Tools and development environment

- Python
- Streamlit for the web interface
- Google's official `google-genai` Python SDK for Gemini
- `python-dotenv` to load a local API key from `.env`
- Default Gemini model: `gemini-4-neon` (configurable with `MODEL_NAME`)
- Developed to run locally from a terminal in VS Code

## Features

1. **Explain Topic** — asks Gemini for a clear explanation and example.
2. **Summarize Topic** — asks Gemini for a short, understandable summary.
3. **Generate Quiz** — asks Gemini for multiple-choice questions and an
   explained answer key. Choose between 3 and 10 questions.

## Setup and execution

### 1. Check Python

Use Python 3.11 or newer. In PowerShell, check the installed version:

```powershell
python --version
```

### 2. Create and activate a virtual environment

Run these commands from the project folder:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell prevents environment activation, use the virtual environment's
Python directly for installation and launch:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

### 3. Install dependencies

With the virtual environment active:

```powershell
python -m pip install -r requirements.txt
```

### 4. Set the Gemini API key

Copy `.env.example` to a new file named `.env` in the project folder. Replace
the example value with your own Gemini API key. Keep `.env` private; it is
excluded by `.gitignore`. Do not paste the key into `app.py` or commit it.

Example `.env` format:

```text
GEMINI_API_KEY=your_real_key_goes_here
MODEL_NAME=gemini-4-neon
```

Get an API key from Google AI Studio and follow the current Google AI terms and
account requirements. Never share the key publicly.

`MODEL_NAME` is optional; if it is missing or blank, the app uses
`gemini-4-neon`. To select another model, use a model ID currently listed by
Google and check that model's quota for the same AI Studio project as your key.

### Available text-generation model options

The installed `google-genai` SDK (version 3.12.0) accepts a model ID in its
`generate_content` call. At the time this project was checked, Google's model
documentation listed these text-capable options, and the API's model-list
response for the configured key showed the `generateContent` action for them:

- `gemini-4-carbon`
- `gemini-helium`
- `gemini-4-hydrogen`
- `gemini-3.8-flash`
- `gemini-3.6-flash`
- `gemini-3.5-flash-lite`
- `gemini-3.1-flash-lite`

Being listed does **not** guarantee that your project has quota for a model.
Do not assume any option has free-tier quota; check the current per-model
limits before choosing one.

### Check model quota in Google AI Studio

1. Sign in to [Google AI Studio](https://aistudio.google.com/).
2. Open the [Gemini API rate limits page](https://aistudio.google.com/rate-limit)
   and select the Google Cloud project associated with your API key.
3. Check the selected model's request and token limits (including RPM, TPM, and
   requests per day) and current usage. Limits vary by model and project.
4. If a model shows a zero limit, do not expect switching to fix the issue
   unless AI Studio shows usable quota for the alternative. Update `MODEL_NAME`
   in `.env` only after checking that alternative's limits.

### 5. Start the application

```powershell
python -m streamlit run app.py
```

Streamlit prints a local URL in the terminal. Open that URL in a browser.

## Testing and results

The repository's `TEST_CASES.md` lists test scenarios and records which checks
were actually performed. A real Gemini response requires a valid API key and a
working network connection; do not treat a UI or syntax check as proof that the
live API works.

## Limitations

- The application needs internet access and a valid Gemini API key.
- Gemini output can be incomplete or incorrect; verify important study facts.
- The app does not save topics, responses, or quiz scores.
- The prompt is limited to 500 characters to keep this demonstration simple.
- API availability, quotas, and model names can change; consult current Google
  Gemini documentation if a request fails.

## Challenges and future improvements

The application needs to manage the API key without exposing it and provide
helpful feedback when a request fails. It uses a local `.env` file and reports
Gemini API errors in the interface. Possible improvements include difficulty
levels, downloadable notes, more quiz formats, and saved study history with
appropriate privacy protections.
