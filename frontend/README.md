# AI StudyMate — Session 3 Frontend

A Streamlit-only frontend prototype for the AI StudyMate Document Q&A + Learning Companion project.

## Features
- Sidebar PDF uploader, process button and document status
- Chat Q&A layout with source filename/page reference area
- Summary generation layout
- Sample MCQ quiz with score and explanations
- Progress dashboard with topics, scores and weak areas

## Important
This is a **frontend prototype**. The answers, source citation, summary, quiz questions and dashboard topic statistics use dummy/sample data. It does not yet extract PDF text or call Gemini/ChromaDB. During backend integration, connect the UI to the RAG pipeline so answers are based only on retrieved PDF passages and source pages come from chunk metadata.

## Run locally
1. Install Python 3.10 or later.
2. Open a terminal in this project folder.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the app:
   ```bash
   streamlit run app.py
   ```

## GitHub safety
- Do not commit `.env`, API keys, credentials, or private PDFs.
- Keep real API keys in environment variables or a local `.env` file.
- `.gitignore` is included.
