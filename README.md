# Slide Critic

An AI-assisted app that reviews PowerPoint slides, built with Python, Streamlit and the Gemini API.

## Features
- Flags crowded slides and small text
- Estimates speaking time
- Suggests a shorter version and a presenting tip using AI

## Run it
1. pip install -r requirements.txt
2. streamlit run app.py
3. Enter your own Gemini API key in the sidebar

## Limitations
- Skips text in tables and grouped shapes
- Misses font sizes inherited from the template
- Slide text is sent to Google for AI feedback
