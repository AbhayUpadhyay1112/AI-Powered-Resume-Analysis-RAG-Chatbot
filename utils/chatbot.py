import os
import time

import streamlit as st
from dotenv import load_dotenv
from google import genai

from utils.vector_store import get_vector_store

load_dotenv()

# Gemini Client
client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)


def retrieve_docs(query, k=8):

    vector_store = get_vector_store()

    if vector_store is None:
        return []

    docs = vector_store.max_marginal_relevance_search(
        query=query,
        k=k,
        fetch_k=30
    )

    print("\n========== RETRIEVED CHUNKS ==========\n")

    for i, doc in enumerate(docs):

        print(f"\nChunk {i+1}")
        print(doc.page_content[:300])
        print("-" * 50)

    return docs


def build_qa_prompt(context, question):

    return f"""
You are a Resume PDF Assistant.

Answer ONLY from the provided resume context.

Rules:
1. Use only the resume information.
2. Do not invent information.
3. Give concise and accurate answers.
4. If information is unavailable, reply exactly:
I could not find that information in the document.

Resume Context:
{context}

Question:
{question}

Answer:
"""


def build_review_prompt(context):

    return f"""
You are a Senior Technical Recruiter,
ATS Expert and Software Engineering Hiring Manager.

Analyze the resume and provide:

1. Resume Summary
2. Strengths
3. Weaknesses
4. Missing Technical Skills
5. Missing Projects
6. ATS Improvements
7. Resume Formatting Improvements
8. Recommended Certifications
9. Recommended Technologies To Learn
10. Interview Readiness
11. ATS Score (0-100)
12. Resume Rating (0-10)

Give practical and detailed suggestions.

Resume:

{context}
"""


def ask_question(question):

    question_lower = question.lower()

    docs = retrieve_docs(question)

    if not docs:
        return (
            "No document has been loaded yet.",
            []
        )

    # Retrieved Context
    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    # Full Resume Context
    full_context = st.session_state.get(
        "full_resume_text",
        context
    )

    review_keywords = [
        "review",
        "resume review",
        "resume feedback",
        "resume analysis",
        "improvement",
        "improve",
        "suggestion",
        "suggestions",
        "weakness",
        "weaknesses",
        "skills missing",
        "missing skills",
        "ats",
        "ats score",
        "need for improvement",
        "improvements",
        "improve resume",
        "resume score",
        "rate my resume"
    ]

    # Resume Review
    if any(
        keyword in question_lower
        for keyword in review_keywords
    ):

        prompt = build_review_prompt(
            full_context
        )

    # LinkedIn About
    elif any(
        keyword in question_lower
        for keyword in [
            "linkedin summary",
            "linkedin about",
            "linkedin profile"
        ]
    ):

        prompt = f"""
Create a professional LinkedIn About section.

Use first-person language.

Resume:

{full_context}
"""

    # Professional Summary
    elif any(
        keyword in question_lower
        for keyword in [
            "profile summary",
            "resume summary",
            "professional summary"
        ]
    ):

        prompt = f"""
Create a professional profile summary
for a fresher Software Developer.

Resume:

{full_context}
"""

    # Cover Letter
    elif any(
        keyword in question_lower
        for keyword in [
            "cover letter",
            "generate cover letter"
        ]
    ):

        prompt = f"""
Create a professional Software Developer
cover letter based on this resume.

Resume:

{full_context}
"""

    # Interview Questions
    elif any(
        keyword in question_lower
        for keyword in [
            "interview questions",
            "mock interview",
            "interview preparation"
        ]
    ):

        prompt = f"""
Based on this resume generate:

1. Top 20 Interview Questions
2. Sample Answers
3. Weak Areas To Improve
4. Important Topics To Study

Resume:

{full_context}
"""

    # Normal Resume QA
    else:

        prompt = build_qa_prompt(
            context=context,
            question=question
        )

    # Retry Logic
    for attempt in range(5):

        try:

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            answer = ""

            try:
                answer = response.text
            except Exception:
                pass

            answer = (answer or "").strip()

            if not answer:
                answer = "No response generated."

            return answer, docs

        except Exception as e:

            print(
                f"Gemini attempt {attempt + 1} failed: {e}"
            )

            time.sleep(5)

    return (
        "Gemini is currently busy (503). Please try again after a few minutes.",
        docs
    )