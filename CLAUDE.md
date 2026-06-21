# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the App

```powershell
# Install dependencies
pip install -r requirements.txt

# Start the Streamlit app
streamlit run app.py
```

Or use the provided launcher:
```
start.bat
```

## Environment Setup

Copy `.env.example` to `.env` and set your Gemini API key:
```
GEMINI_API_KEY=your_api_key_here
```

The API key can also be entered at runtime via the sidebar in the UI.

## Architecture

This is a **Streamlit single-page app** (`app.py`) that functions as a multi-tool AI writing assistant powered by Google Gemini (`gemini-2.0-flash`).

**Key design pattern**: `app.py` handles all UI/routing; the `tools/` modules handle only prompt construction and Gemini API calls. Tools are imported lazily inside button handlers (not at module top-level) to avoid loading unused tools on startup.

**`config.py`** is the single source of truth for the Gemini client. All tool modules import `get_model()` from here — never call `genai` directly in tool files.

```
app.py          — sidebar navigation, all Streamlit UI, routes to tool functions
config.py       — loads .env, configures genai, exposes get_model() and is_api_key_set()
tools/
  blog_writer.py      — generate_blog_post(), generate_blog_outline()
  email_writer.py     — generate_email_reply(), compose_new_email()
  summarizer.py       — summarize_text(), extract_key_points()
  translator.py       — translate_text(), detect_and_translate(), LANGUAGES list
  rewriter.py         — proofread_and_correct(), rewrite_with_tone(), expand_text()
  title_generator.py  — generate_titles(), generate_headings()
  social_media.py     — generate_social_post(), repurpose_content(), PLATFORMS dict
```

**Adding a new tool**: create a module in `tools/`, add an entry to the `TOOLS` dict in `app.py`, and add a corresponding `elif tool == "..."` UI block.

## Model & Temperature

`get_model(temperature=0.7)` is the default. Tool functions pass a custom temperature when appropriate (e.g., `0.75` for creative blog writing). The model is always `gemini-2.0-flash`.
