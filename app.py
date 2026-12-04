
import streamlit as st
from groq import Groq

# PAGE CONFIGURATION
st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🎯",
    layout="centered"
)

# CUSTOM CSS
st.markdown("""
<style>

/* Main title */
.main-title {
    font-size: 32px;
    font-weight: 750;
    text-align: center;
    color: #2563eb;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 15px;
    margin-bottom: 30px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    border-right: 1px solid #e5e7eb;
}

/* Dropdown and radio labels */
.stSelectbox label,
.stRadio label {
    font-weight: 600;
}

/* Generate button */
.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 10px 20px;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button:hover {
    background-color: #1d4ed8;
    color: white;
    border: none;
}

/* Question container */
.question-card {
    padding: 15px;
    margin: 10px 0;
    border: 1px solid #e5e7eb;
    border-left: 4px solid #3b82f6;
    border-radius: 8px;
    background-color: #f8fafc;
}

/* Section headings */
.section-heading {
    font-size: 21px;
    font-weight: 700;
    margin-bottom: 10px;
}

</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown(
    '<div class="main-title">🎯 AI INTERVIEW ASSISTANT</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your smart companion for interview preparation</div>',
    unsafe_allow_html=True
)

st.divider()


# SIDEBAR
st.sidebar.title("⚙️ Settings")
st.sidebar.caption("Customize your interview")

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
    ["Beginner", "Intermediate", "Advanced"],
    horizontal=False
)

st.sidebar.divider()
st.sidebar.caption("Created by Aafrin Banu")


# MAIN CONTENT
st.markdown(
    '<div class="section-heading">🚀 Prepare for Your Interview</div>',
    unsafe_allow_html=True
)

st.write(
    "Select your preferred job role and difficulty level "
    "from the sidebar to generate interview questions."
)

# SELECTED OPTIONS
col1, col2 = st.columns(2)

with col1:
    st.info(f"💼 **Role:** {role}")

with col2:
    st.info(f"📊 **Level:** {difficulty}")


st.write("")


# GROQ API
key = st.secrets["groq_api_key"]
client = Groq(api_key=key)


# GENERATE QUESTIONS
if st.button("✨ Generate Questions", use_container_width=True):

    prompt = (
        f"Generate exactly 5 technical interview questions "
        f"for the role of {role} at {difficulty} difficulty level. "
        "Number each question clearly."
    )

    try:
        with st.spinner("Generating your interview questions..."):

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

        st.success("Questions generated successfully!")

        st.markdown("### 📝 Interview Questions")

        questions = output.split("\n")

        for question in questions:
            if question.strip():
                st.markdown(
                    f'<div class="question-card">{question}</div>',
                    unsafe_allow_html=True
                )

    except Exception as e:
        st.error(f"Error: {e}")


# FOOTER
st.divider()

st.markdown(
    "<center style='color:#94a3b8; font-size:13px;'>"
    "AI Interview Assistant · Powered by Groq"
    "</center>",
    unsafe_allow_html=True
)
