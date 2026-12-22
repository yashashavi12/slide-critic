import streamlit as st
from pptx import Presentation
from google import genai

st.set_page_config(page_title="Slide Critic", page_icon="🎯")
st.title("Slide Critic")
st.caption("Clearer slides, more confident presentations.")
key = st.sidebar.text_input("Gemini API key", type="password")
file = st.file_uploader("Upload a PowerPoint", type="pptx")

if file:
    slides = []
    for slide in Presentation(file).slides:
        frames = [s.text_frame for s in slide.shapes if s.has_text_frame]
        text = "\n".join(f.text for f in frames)
        sizes = [r.font.size.pt for f in frames for p in f.paragraphs
                 for r in p.runs if r.font.size]
        slides.append((text, sizes))

    total = sum(len(t.split()) for t, _ in slides)
    a, b, c = st.columns(3)
    a.metric("Slides", len(slides))
    b.metric("Crowded slides", sum(len(t.split()) > 40 for t, _ in slides))
    c.metric("Minutes to read aloud", round(total / 130, 1))

    for i, (text, sizes) in enumerate(slides, 1):
        words = len(text.split())
        st.subheader(f"Slide {i}: {words} words")
        if words > 40:
            st.warning("Crowded. Try cutting some text.")
        if sizes and min(sizes) < 18:
            st.warning("Some text is smaller than 18 pt.")
        if text.strip() and st.button("Get AI feedback", key=f"ai{i}"):
            if not key:
                st.error("Enter your API key in the sidebar.")
            else:
                try:
                    client = genai.Client(api_key=key)
                    for name in ["gemini-3.1-flash-lite",
                                 "gemini-3.5-flash",
                                 "gemini-3.8-flash"]:
                        try:
                            reply = client.models.generate_content(
                                model=name,
                                contents="Give one shorter version of this "
                                         "slide and one presenting tip:\n" + text)
                            break
                        except Exception:
                            if name == "gemini-3.8-flash":
                                raise
                    st.write(reply.text)
                except Exception as e:
                    st.error(f"Error: {e}")
        
