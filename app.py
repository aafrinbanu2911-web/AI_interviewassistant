
import streamlit as st
from groq import Groq
st.set_page_config(page_title="AI Interview Assistant")
st.title("AI INTERVIEW ASSISTANT")
st.caption("Created by Aafrin Banu")
st.sidebar.title("Interview Settings")
st.sidebar.write("Customize your interview")
role = st.sidebar.selectbox(
    "Select Job Role",
    ["Python Developer", "Java Developer",
     "Data Analyst", "Full Stack Developer"]
)
difficulty = st.sidebar.radio(
    "Select Difficulty Level",
    ["Beginner", "Intermediate", "Advanced"]
)
key = st.secrets["groq_api_key"]
client = Groq(api_key=key)
if st.button("Generate Questions"):
    prompt = (
        "Generate 5 interview questions for the role of "
        + role +
        " at "
        + difficulty +
        " difficulty level."
    )
    with st.spinner("Generating interview questions..."):
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a technical interviewer with 10 years of experience."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7
        )

        output = response.choices[0].message.content
    st.subheader("Your Interview Questions")
    st.write(output)
