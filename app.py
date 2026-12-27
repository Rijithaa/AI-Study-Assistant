import os
from pathlib import Path

import streamlit as st
import httpx2
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

PROJECT_ROOT = Path(__file__).resolve().parent
load_dotenv(dotenv_path=PROJECT_ROOT / ".env")

SYSTEM_INSTRUCTION = (
    "You are a friendly AI Study Assistant. Help learners understand topics "
    "in simple, clear English. Be accurate, supportive, and well organized. "
    "If a request is unclear, explain what information would help."
)
MODEL_NAME = os.getenv("MODEL_NAME", "gemini-4-neon").strip() or "gemini-4-neon"
MAX_TOPIC_LENGTH = 500
REQUEST_TIMEOUT_SECONDS = 60


def create_prompt(feature, topic, question_count):
    """Create the request for the selected study feature."""
    if feature == "Explain Topic":
        return f"Explain this topic in simple English, using a clear example: {topic}"
    if feature == "Summarize Topic":
        return f"Write a short, understandable summary of this topic: {topic}"
    return (
        f"Create {question_count} multiple-choice practice questions about "
        f"this topic. Include four choices per question, then give an answer "
        f"key with a short explanation for each answer: {topic}"
    )


def show_api_error(error, api_key):
    """Show the API error category and details without exposing the key."""
    status_code = error.code
    api_status = str(getattr(error, "status", "") or "")
    message = str(getattr(error, "message", "") or error)
    if api_key:
        message = message.replace(api_key, "[REDACTED]")

    details = message.lower()
    if status_code in (401, 403):
        category = "Gemini authentication or permission error"
    elif status_code == 404 or (
        status_code == 400 and "model" in details
    ):
        category = "Gemini model or request error"
    elif status_code == 429:
        if "quota" in details or "limit: 0" in details or "per day" in details:
            category = "Gemini quota exceeded"
        else:
            category = "Gemini rate limit reached"
    else:
        category = "Gemini API error"

    st.error(
        f"{category} ({type(error).__name__}, HTTP {status_code}, "
        f"{api_status}): {message}"
    )


st.set_page_config(page_title="AI Study Assistant", page_icon="📚")
st.title("📚 AI Study Assistant")
st.write("Choose a study tool, enter a topic, and learn with help from Gemini.")

with st.sidebar:
    st.header("Study tool")
    selected_feature = st.selectbox(
        "What would you like to do?",
        ["Explain Topic", "Summarize Topic", "Generate Quiz"],
    )
    question_count = 5
    if selected_feature == "Generate Quiz":
        question_count = st.slider("Number of questions", min_value=3, max_value=10, value=5)

topic = st.text_area(
    "Enter a topic",
    placeholder="For example: photosynthesis or the water cycle",
    max_chars=MAX_TOPIC_LENGTH,
)
st.caption(f"Topic length limit: {MAX_TOPIC_LENGTH} characters.")

if st.button("Generate", type="primary", use_container_width=True):
    cleaned_topic = topic.strip()
    if not cleaned_topic:
        st.error("Enter a topic before generating a response.")
    elif len(cleaned_topic) > MAX_TOPIC_LENGTH:
        st.error(f"Keep the topic to {MAX_TOPIC_LENGTH} characters or fewer.")
    else:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            st.error("Gemini API key not found. Add GEMINI_API_KEY to your .env file.")
        else:
            prompt = create_prompt(selected_feature, cleaned_topic, question_count)
            try:
                client = genai.Client(
                    api_key=api_key,
                    http_options=types.HttpOptions(
                        timeout=REQUEST_TIMEOUT_SECONDS * 1000
                    ),
                )
                with st.spinner("Gemini is preparing your study material..."):
                    response = client.models.generate_content(
                        model=MODEL_NAME,
                        contents=prompt,
                        config={"system_instruction": SYSTEM_INSTRUCTION},
                    )
                if response.text:
                    st.subheader(selected_feature)
                    st.markdown(response.text)
                else:
                    st.warning("Gemini returned an empty response. Please try again.")
            except errors.APIError as error:
                show_api_error(error, api_key)
            except httpx2.TimeoutException as error:
                message = str(error).replace(api_key, "[REDACTED]")
                st.error(
                    f"Gemini request timed out after {REQUEST_TIMEOUT_SECONDS} seconds "
                    f"({type(error).__name__}): {message}"
                )
            except httpx2.RequestError as error:
                message = str(error).replace(api_key, "[REDACTED]")
                st.error(
                    f"Could not connect to Gemini ({type(error).__name__}): "
                    f"{message} Check your network and try again."
                )
