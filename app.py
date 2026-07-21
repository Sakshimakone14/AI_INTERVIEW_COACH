import os
import streamlit as st
from dotenv import load_dotenv

from agno.agent import Agent
from agno.models.openrouter import OpenRouter


# -----------------------------
# Load Environment Variables
# -----------------------------
load_dotenv()

OPENROUTER_API_KEY = os.getenv("openRouter")

if not OPENROUTER_API_KEY:
    st.error("OPENROUTER_API_KEY not found in .env")
    st.stop()


# -----------------------------
# Create AI Agent
# -----------------------------
agent = Agent(
    model=OpenRouter(
        id="openai/gpt-4.1-mini",
        api_key=OPENROUTER_API_KEY,
    ),
    markdown=True,
)


# -----------------------------
# Streamlit Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Interview Coach",
    page_icon="🎯",
    layout="wide"
)


st.title("🎯 AI Interview Coach")
st.write("Practice your interview with AI.")


# -----------------------------
# Session State
# -----------------------------
if "question" not in st.session_state:
    st.session_state.question = ""


# -----------------------------
# Interview Options
# -----------------------------
interview_type = st.selectbox(
    "Interview Type",
    ["HR", "Technical", "Behavioral"]
)


job_role = st.selectbox(
    "Job Role",
    [
        "Python Developer",
        "Java Developer",
        "Frontend Developer",
        "AI/ML Engineer",
        "Data Analyst",
    ]
)


difficulty = st.selectbox(
    "Difficulty",
    ["Easy", "Medium", "Hard"]
)


# -----------------------------
# Generate Question
# -----------------------------
if st.button("Generate Interview Question"):

    prompt = f"""
Generate ONE {difficulty} level {interview_type} interview question
for a {job_role}.

Return only the interview question.
"""

    response = agent.run(prompt)

    st.session_state.question = response.content


# -----------------------------
# Display Question & Answer
# -----------------------------
if st.session_state.question:

    st.subheader("📝 Interview Question")

    st.info(st.session_state.question)


    answer = st.text_area(
        "Your Answer",
        height=200
    )


    # -----------------------------
    # Evaluate Answer
    # -----------------------------
    if st.button("Evaluate My Answer"):

        if answer.strip() == "":
            st.warning("Please enter your answer.")

        else:

            evaluation_prompt = f"""
You are an expert interviewer.

Interview Question:
{st.session_state.question}

Candidate Answer:
{answer}

Evaluate the candidate's answer.

Return the evaluation in this format:

Score: /10

Strengths:
- Mention what the candidate did well.

Weaknesses:
- Mention weaknesses ONLY if the answer actually has problems.
- If the answer is good, write:
  "No major weaknesses found."

Suggestions:
- Give improvement suggestions only if required.

Be fair and realistic.
Do not create unnecessary weaknesses.
"""


            evaluation = agent.run(evaluation_prompt)


            st.subheader("📊 Interview Feedback")

            st.write(evaluation.content)
