"""AI StudyMate - Streamlit entry point (skeleton).

Each page below is a placeholder. Real logic will live in the src/ package
and be added after the first review.
"""
import streamlit as st

st.set_page_config(page_title="AI StudyMate", page_icon="📚", layout="wide")

PAGES = ["Upload", "Ask", "Summaries", "Quiz", "Flashcards", "Progress"]

st.sidebar.title("AI StudyMate")
page = st.sidebar.radio("Go to", PAGES)

st.title(f"📚 {page}")

if page == "Upload":
    files = st.file_uploader("Upload study PDFs", type="pdf", accept_multiple_files=True)
    if files:
        st.info(f"{len(files)} file(s) selected. Processing will be added soon.")
elif page == "Ask":
    st.text_input("Ask a question about your documents")
    st.caption("Answers will show the file name and page number.")
elif page == "Summaries":
    st.caption("Topic-wise summaries and revision points will appear here.")
elif page == "Quiz":
    st.caption("MCQs and short-answer questions will appear here.")
elif page == "Flashcards":
    st.caption("Revision flashcards will appear here.")
elif page == "Progress":
    st.caption("Quiz scores and weak topics will appear here.")
