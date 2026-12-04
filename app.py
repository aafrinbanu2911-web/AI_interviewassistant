
import streamlit as st
from groq import Groq
st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🎯",
    layout="wide"
)
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #172554);
    color: white;
}
.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #60a5fa;
    text-align: center;
}

.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 17px;
    margin-bottom: 35px;
}

.section-title {
    color: #93c5fd;
    font-size: 23px;
    font-weight: bold;
}

.question-card {
    background-color: #1e293b;
    border: 1px solid #334155;
    padding: 18px;
    border-radius: 12px;
    margin-bottom: 12px;
    color: #f8fafc;
}

div.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    border: none;
    height: 48px;
    font-weight: bold;
    width: 100%;
}

div.stButton > button:hover {
    background-color: #1d4ed8;
    color: white;
    border: none;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.markdown(
    '<div class="main-title">🎯 AI INTERVIEW ASSISTANT</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Prepare smarter. Practice better. Crack your interview.</div>',
    unsafe_allow_html=True
)

# SIDEBAR
st.sidebar.title("⚙️ Interview Settings")
st.sidebar.write("Customize your interview experience.")

role = st.sidebar.selectbox(
    "💼 Select Job Role",
    [
        "Python Developer",
        "Java Developer",
        "Data Analyst",
        "Full Stack Developer"
    ]
)

difficulty = st.sidebar.radio(
    "📊 Difficulty Level",
    ["Beginner", "Intermediate", "Advanced"]
)

st.sidebar.markdown("---")
st.sidebar.caption("Created by Aafrin Banu")


st.markdown('<div class="section-title">🚀 Start Your Preparation</div>',
            unsafe_allow_html=True)

st.write("Generate AI-powered interview questions based on your selected role and difficulty.")

col1, col2 = st.columns(2)

with col1:
    st.info(f"**Selected Role:** {role}")

with col2:
    st.info(f"**Difficulty:** {difficulty}")

# GROQ CLIENT
key = st.secrets["groq_api_key"]
client = Groq(api_key=key)

# GENERATE QUESTIONS
if st.button("✨ Generate Interview Questions"):

    prompt = (
        f"Generate exactly 5 technical interview questions "
        f"for a {role} at {difficulty} difficulty level. "
        "Number each question clearly."
    )

    try:
        with st.spinner("🤖 AI is preparing your interview questions..."):

            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=[
                    {
                        "role": "system",
                        "content": "You are an experienced technical interviewer with 10 years of experience."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7
            )

            output = response.choices[0].message.content

        st.success("Your interview questions are ready!")

        st.markdown(
            '<div class="section-title">📝 Your Interview Questions</div>',
            unsafe_allow_html=True
        )

        
        questions = output.split("\n")

        for question in questions:
            if question.strip():
                st.markdown(
                    f'<div class="question-card">{question}</div>',
                    unsafe_allow_html=True
                )

    except Exception as e:
        st.error(f"Something went wrong: {e}")
st.markdown("---")
st.markdown(
    "<center style='color:#94a3b8;'>AI Interview Assistant | Powered by Groq</center>",
    unsafe_allow_html=True
)

