import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="AI StudyMate",
    page_icon="📘",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -------------------- Sample data (temporary frontend placeholders) --------------------
SAMPLE_SUMMARY = """
- AI StudyMate helps students learn from their own study PDFs.
- The RAG workflow retrieves relevant passages before generating an answer.
- PyMuPDF extracts text and page numbers from uploaded PDFs.
- ChromaDB stores and retrieves document chunks using vector similarity.
- Gemini generates answers and learning material using retrieved evidence.
"""

SAMPLE_QUESTIONS = [
    {
        "topic": "RAG",
        "question": "What does RAG stand for?",
        "options": [
            "Rapid Answer Generation",
            "Retrieval-Augmented Generation",
            "Reliable AI Gateway",
            "Retrieved Answer Graph",
        ],
        "answer": "Retrieval-Augmented Generation",
        "explanation": "RAG retrieves relevant information first and then uses it to generate a grounded response.",
    },
    {
        "topic": "PDF extraction",
        "question": "Which library is planned for extracting PDF text page by page?",
        "options": ["Streamlit", "SQLite", "PyMuPDF", "ChromaDB"],
        "answer": "PyMuPDF",
        "explanation": "PyMuPDF extracts text page by page and allows page metadata to be retained.",
    },
    {
        "topic": "Vector database",
        "question": "What is ChromaDB mainly used for in AI StudyMate?",
        "options": [
            "Designing the interface",
            "Storing and retrieving vector embeddings",
            "Creating PDF files",
            "Storing passwords",
        ],
        "answer": "Storing and retrieving vector embeddings",
        "explanation": "ChromaDB stores vectors with text and metadata and retrieves relevant chunks.",
    },
]

# -------------------- Session state --------------------
defaults = {
    "processed": False,
    "file_name": "",
    "messages": [],
    "summary_ready": False,
    "quiz_submitted": False,
    "quiz_score": None,
    "quiz_answers": {},
    "attempts": [],
}
for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# -------------------- Sidebar --------------------
with st.sidebar:
    st.title("📘 AI StudyMate")
    st.caption("Your personal document learning companion")
    st.divider()

    st.subheader("📄 Upload your notes")
    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"],
        help="Upload a text-based PDF to prepare it for learning.",
    )

    if uploaded_file is not None:
        st.info(f"Selected: **{uploaded_file.name}**")
        if st.button("⚙️ Process document", use_container_width=True, type="primary"):
            st.session_state.processed = True
            st.session_state.file_name = uploaded_file.name
            st.session_state.messages = []
            st.session_state.summary_ready = False
            st.success("Document marked as processed (frontend demo).")
    else:
        st.caption("No PDF selected yet.")

    if st.session_state.processed:
        st.success("● Document ready")
        st.caption(f"File: {st.session_state.file_name}")
    else:
        st.warning("● Waiting for a document")

    
# -------------------- Main header --------------------
st.title("Welcome to AI StudyMate 👋")
st.write("Learn from your notes with document Q&A, summaries, quizzes and progress tracking.")


    
# -------------------- Tabs --------------------
chat_tab, summary_tab, quiz_tab, progress_tab = st.tabs(
    ["💬 Chat Q&A", "📝 Summary", "🧠 Quiz", "📊 Progress Dashboard"]
)

with chat_tab:
    st.subheader("Ask your document")
    st.caption("Answers in this frontend demo are sample placeholders, not live PDF-grounded answers.")

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message.get("source"):
                st.caption(f"📍 Source: {message['source']}")

    question = st.chat_input(
        "Ask a question about your uploaded notes...",
        disabled=not st.session_state.processed,
    )
    if question:
        st.session_state.messages.append({"role": "user", "content": question})
        # Dummy response for layout demonstration only.
        demo_answer = (
            "This is a placeholder answer for the frontend demonstration. "
            "During backend integration, the system will retrieve relevant passages "
            "from your uploaded PDF and answer only from that evidence."
        )
        st.session_state.messages.append({
            "role": "assistant",
            "content": demo_answer,
            "source": "Sample_Notes.pdf · Page 2 (dummy source)",
        })
        st.rerun()

    st.markdown("#### 📚 Source reference")
    if st.session_state.messages and st.session_state.messages[-1]["role"] == "assistant":
        st.success("Sample_Notes.pdf · Page 2")
        st.caption("Dummy source reference — real filename and page number will come from retrieved PDF chunks.")
    else:
        st.info("The source filename and page number will appear here after an answer is generated.")

with summary_tab:
    st.subheader("Revision summary")
    st.write("Generate a short summary to revise the important points in your notes.")
    if st.button("✨ Generate summary", type="primary", disabled=not st.session_state.processed):
        st.session_state.summary_ready = True
    if st.session_state.summary_ready:
        st.markdown("### Summary of your notes")
        st.markdown(SAMPLE_SUMMARY)
        st.caption("Demo content only — the backend will generate this from the uploaded PDF.")
    else:
        st.info("Your generated summary will be displayed here.")

with quiz_tab:
    st.subheader("Test your understanding")
    st.write("Sample multiple-choice questions for checking the quiz interface.")
    if not st.session_state.processed:
        st.info("Upload and process a PDF to enable the quiz demo.")
    else:
        with st.form("quiz_form"):
            selected = {}
            for index, item in enumerate(SAMPLE_QUESTIONS):
                st.markdown(f"**Q{index + 1}. {item['question']}**")
                selected[index] = st.radio(
                    "Choose one answer:",
                    item["options"],
                    key=f"quiz_question_{index}",
                    index=None,
                )
                st.divider()
            submitted = st.form_submit_button("Submit quiz", type="primary")

        if submitted:
            score = sum(
                1 for i, item in enumerate(SAMPLE_QUESTIONS)
                if selected[i] == item["answer"]
            )
            st.session_state.quiz_score = score
            st.session_state.quiz_answers = selected
            st.session_state.quiz_submitted = True
            st.session_state.attempts.append({
                "date": datetime.now().strftime("%d %b %Y"),
                "score": score,
                "total": len(SAMPLE_QUESTIONS),
            })

        if st.session_state.quiz_submitted:
            score = st.session_state.quiz_score
            st.metric("Your score", f"{score}/{len(SAMPLE_QUESTIONS)}",
                      f"{round(score / len(SAMPLE_QUESTIONS) * 100)}%")
            for i, item in enumerate(SAMPLE_QUESTIONS):
                choice = st.session_state.quiz_answers.get(i)
                if choice == item["answer"]:
                    st.success(f"Q{i + 1}: Correct")
                else:
                    st.error(f"Q{i + 1}: Correct answer — {item['answer']}")
                st.caption(item["explanation"])
            if st.button("Try again"):
                st.session_state.quiz_submitted = False
                st.session_state.quiz_score = None
                st.session_state.quiz_answers = {}
                st.rerun()

with progress_tab:
    st.subheader("Your learning progress")
    st.caption("Illustrative dashboard data for the Session 3 frontend.")
    col1, col2, col3 = st.columns(3)
    col1.metric("Topics covered", "6", "2 this week")
    col2.metric("Latest quiz score",
                f"{st.session_state.quiz_score}/{len(SAMPLE_QUESTIONS)}"
                if st.session_state.quiz_score is not None else "—")
    col3.metric("Study streak", "3 days")

    st.markdown("#### Topics covered")
    st.write("Python basics · PDF processing · RAG · Embeddings · ChromaDB · Gemini API")
    st.markdown("#### Topic progress (sample)")
    st.progress(0.80, text="RAG — 80%")
    st.progress(0.65, text="PDF processing — 65%")
    st.progress(0.45, text="Embeddings — 45%")

    st.markdown("#### Weak areas to revise")
    st.warning("Embeddings and semantic search — sample weak areas")
    st.markdown("#### Quiz history")
    if st.session_state.attempts:
        st.dataframe(st.session_state.attempts, use_container_width=True, hide_index=True)
    else:
        st.info("Quiz attempts will appear here after you submit a quiz.")

