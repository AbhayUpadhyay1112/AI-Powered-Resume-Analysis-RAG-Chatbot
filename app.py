import streamlit as st
import tempfile

from utils.pdf_loader import load_pdf
from utils.text_splitter import split_documents
from utils.vector_store import create_vector_store
from utils.chatbot import ask_question
from utils.resume_parser import extract_resume_info

st.set_page_config(
    page_title="📚 Resume PDF Chatbot",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Resume PDF Chatbot")

# ----------------------------
# Session State
# ----------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "db_created" not in st.session_state:
    st.session_state.db_created = False

if "last_file" not in st.session_state:
    st.session_state.last_file = None

if "full_resume_text" not in st.session_state:
    st.session_state.full_resume_text = ""

# ----------------------------
# Upload PDF
# ----------------------------

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file:

    # New PDF uploaded
    if uploaded_file.name != st.session_state.last_file:

        st.session_state.last_file = uploaded_file.name
        st.session_state.db_created = False
        st.session_state.messages = []
        st.session_state.full_resume_text = ""

    try:

        st.info(
            f"📄 Uploaded File: {uploaded_file.name}"
        )

        # Save PDF temporarily
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as tmp:

            tmp.write(
                uploaded_file.getvalue()
            )

            temp_path = tmp.name

        # ----------------------------
        # Load PDF
        # ----------------------------

        docs = load_pdf(temp_path)

        st.success(
            f"PDF Loaded Successfully ({len(docs)} pages)"
        )

        # ----------------------------
        # Extract Text
        # ----------------------------

        full_text = "\n".join(
            doc.page_content
            for doc in docs
        )

        # Store complete resume
        st.session_state.full_resume_text = full_text

        # ----------------------------
        # Resume Info
        # ----------------------------

        info = extract_resume_info(
            full_text
        )

        st.subheader(
            "📌 Resume Information"
        )

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Name",
                info.get("name", "Not Found")
            )

            st.metric(
                "Email",
                info.get("email", "Not Found")
            )

            st.metric(
                "Phone",
                info.get("phone", "Not Found")
            )

        with col2:

            st.metric(
                "GitHub",
                info.get("github", "Not Found")
            )

            st.metric(
                "LinkedIn",
                info.get("linkedin", "Not Found")
            )

        # ----------------------------
        # Chunking
        # ----------------------------

        chunks = split_documents(docs)

        st.success(
            f"Processed {len(chunks)} chunks"
        )

        # ----------------------------
        # Sidebar
        # ----------------------------

        st.sidebar.header(
            "📊 PDF Statistics"
        )

        st.sidebar.metric(
            "Pages",
            len(docs)
        )

        st.sidebar.metric(
            "Chunks",
            len(chunks)
        )

        st.sidebar.write(
            f"📄 {uploaded_file.name}"
        )

        st.sidebar.markdown("---")

        st.sidebar.markdown("""
### 🚀 Quick Commands

- resume review
- ats score
- skills missing
- need for improvement
- linkedin about
- profile summary
- cover letter
- interview questions
""")

        if st.sidebar.button(
            "🗑 Clear Chat"
        ):

            st.session_state.messages = []
            st.rerun()

        # ----------------------------
        # PDF Preview
        # ----------------------------

        with st.expander(
            "📄 Preview PDF Text"
        ):

            st.text_area(
                "Extracted Text",
                full_text[:5000],
                height=300
            )

        # ----------------------------
        # View Chunks
        # ----------------------------

        with st.expander(
            "🧩 View Chunks"
        ):

            for i, chunk in enumerate(chunks):

                st.markdown(
                    f"### Chunk {i+1}"
                )

                st.code(
                    chunk.page_content[:1000],
                    language="text"
                )

        # ----------------------------
        # Create Vector Store
        # ----------------------------

        if not st.session_state.db_created:

            with st.spinner(
                "Creating Vector Database..."
            ):

                create_vector_store(
                    chunks
                )

            st.session_state.db_created = True

            st.success(
                "Vector Database Created Successfully"
            )

        # ----------------------------
        # Chat Section
        # ----------------------------

        st.subheader(
            "💬 Chat With Resume"
        )

        # Chat History

        for msg in st.session_state.messages:

            with st.chat_message(
                msg["role"]
            ):

                st.markdown(
                    msg["content"]
                )

        # Ask Question

        question = st.chat_input(
            "Ask anything about the resume..."
        )

        if question:

            st.session_state.messages.append(
                {
                    "role": "user",
                    "content": question
                }
            )

            with st.chat_message(
                "user"
            ):

                st.markdown(
                    question
                )

            with st.spinner(
                "Searching Resume..."
            ):

                answer, source_docs = ask_question(
                    question
                )

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

            with st.chat_message(
                "assistant"
            ):

                st.markdown(
                    answer
                )

            st.markdown(
                "## 📚 Source Chunks"
            )

            for i, doc in enumerate(
                source_docs
            ):

                with st.expander(
                    f"Chunk {i+1}"
                ):

                    st.code(
                        doc.page_content,
                        language="text"
                    )

    except Exception as e:

        st.error(
            f"Error: {str(e)}"
        )

else:

    st.info(
        "👆 Upload a PDF to begin."
    )