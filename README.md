# 📚 AI-Powered Resume Analysis & RAG Chatbot

An AI-powered Resume Analysis and Question Answering Chatbot built using Retrieval-Augmented Generation (RAG). The application allows users to upload a resume PDF, extract resume information, perform semantic search, ask questions about the resume, generate ATS reviews, identify missing skills, create LinkedIn summaries, generate cover letters, and prepare for interviews.

---

## 🚀 Features

### 📄 Resume Parsing

* Upload PDF resumes
* Extract:

  * Name
  * Email
  * Phone Number
  * GitHub Profile
  * LinkedIn Profile

### 🔍 Semantic Search

* Resume content is converted into embeddings
* ChromaDB stores vector representations
* Retrieves relevant resume sections using similarity search

### 🤖 AI Resume Chatbot

Ask questions like:

* What are my skills?
* What projects do I have?
* What is my education?
* Summarize my experience
* What technologies have I used?

### 📊 ATS Resume Analysis

Generate:

* ATS Score
* Resume Rating
* Resume Review
* Missing Skills
* Resume Improvement Suggestions
* Formatting Suggestions

### 💼 Career Assistance

Generate:

* LinkedIn About Section
* Professional Profile Summary
* Cover Letter
* Interview Questions
* Interview Preparation Guide

### 📚 Source References

* Displays retrieved chunks used to generate answers
* Improves transparency and explainability

---

## 🏗️ System Architecture

PDF Upload
↓
PDF Loader
↓
Text Chunking
↓
Embedding Generation
↓
ChromaDB Vector Store
↓
Semantic Retrieval
↓
Google Gemini
↓
AI Response

---

## 🛠️ Tech Stack

### Programming Language

* Python

### Frontend

* Streamlit

### AI & LLM

* Google Gemini API
* Prompt Engineering
* Retrieval-Augmented Generation (RAG)

### Embeddings

* HuggingFace Embeddings
* BAAI/bge-small-en-v1.5

### Vector Database

* ChromaDB

### NLP

* LangChain

### Utilities

* Python Dotenv

---

## 📂 Project Structure

```text
AI-Powered-Resume-Analysis-RAG-Chatbot/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
│
├── utils/
│   ├── chatbot.py
│   ├── pdf_loader.py
│   ├── resume_parser.py
│   ├── text_splitter.py
│   └── vector_store.py
│
└── README.md
```

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/AbhayUpadhyay1112/AI-Powered-Resume-Analysis-RAG-Chatbot.git

cd AI-Powered-Resume-Analysis-RAG-Chatbot
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Linux/Mac:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

Get Gemini API Key from:

https://aistudio.google.com/

---

## ▶️ Run Application

```bash
streamlit run app.py
```

Application will start at:

```text
http://localhost:8501
```

---

## 💡 Example Questions

### Resume Information

```text
What is my name?
What is my email?
What are my skills?
```

### Experience

```text
Summarize my experience
What internship have I completed?
```

### Projects

```text
List my projects
Explain my Book Finder project
```

### Resume Review

```text
Resume review
ATS score
Need for improvement
Missing skills
Rate my resume
```

### Career Assistance

```text
LinkedIn About
Profile Summary
Cover Letter
Interview Questions
```

---

## 🎯 Key Concepts Used

* Retrieval-Augmented Generation (RAG)
* Large Language Models (LLMs)
* Semantic Search
* Vector Databases
* Embedding Models
* Prompt Engineering
* Natural Language Processing (NLP)
* AI Chatbots

---

## 📈 Future Improvements

* Multi-PDF Support
* Resume vs Job Description Matching
* ATS Keyword Gap Analysis
* Downloadable PDF Reports
* User Authentication
* Conversation Memory
* OpenAI/Groq Fallback Support
* Cloud Deployment

---

## 📸 Screenshots

Add screenshots here:

```text
screenshots/
├── upload.png
├── resume-info.png
├── chat-interface.png
├── ats-review.png
```

---

## 👨‍💻 Author

Abhay Upadhyay

GitHub:
https://github.com/AbhayUpadhyay1112

Live Project Link: https://ai-powered-resume-analysis-rag-chatbot-gs4ijvbifn5dfxvmxwbrwt.streamlit.app/

LinkedIn:
https://linkedin.com/in/abhay-upadhyay

Email:
[abhayupadhyay1112@gmail.com](mailto:abhayupadhyay1112@gmail.com)

---

## ⭐ Project Highlights

* AI-Powered Resume Analysis
* Retrieval-Augmented Generation (RAG)
* Semantic Search with ChromaDB
* Gemini-Powered Resume Assistant
* ATS Optimization Insights
* Interview Preparation Support

Built with ❤️ using Python, Streamlit, LangChain, ChromaDB, HuggingFace Embeddings, and Google Gemini.
