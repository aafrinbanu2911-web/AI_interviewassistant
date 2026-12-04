
import streamlit as st
from groq import Groq
st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🎯",
    layout="centered"
)
st.markdown("""
<style>
.main-title {
    font-size: 32px;
    font-weight: 750;
    text-align: center;
    color: #2563eb;
}
.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 15px;
    margin-bottom: 25px;
}
data-testid="stSidebar"] {
    border-right: 1px solid #e5e7eb;
}

.stSelectbox label,
.stRadio label {
    font-weight: 600;
    color: #334155;
}


.stButton > button {
    background-color: #2563eb !important;
    color: #ffffff !important;
    border: 1px solid #2563eb !important;
    border-radius: 8px;
    padding: 10px 20px;
    font-weight: 600;
}

.stButton > button p,
.stButton > button span {
    color: #ffffff !important;
}

.stButton > button:hover {
    background-color: #1d4ed8 !important;
    border-color: #1d4ed8 !important;
    color: #ffffff !important;
}


.answer-card {
    background-color: #f8fafc;
    border: 1px solid #e2e8f0;
    border-left: 4px solid #3b82f6;
    padding: 16px;
    border-radius: 8px;
    margin-bottom: 12px;
    color: #1e293b;
}


.section-heading {
    font-size: 21px;
    font-weight: 700;
    color: #1e293b;
}

</style>
""", unsafe_allow_html=True)
st.markdown(
    '<div class="main-title">🎯 AI INTERVIEW ASSISTANT</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Prepare smarter. Practice better. Perform confidently.</div>',
    unsafe_allow_html=True
)

st.divider()
st.sidebar.title("⚙️ Interview Settings")
st.sidebar.caption("Customize your preparation")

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
st.markdown("### 💡 Extra Interview Tips")

tip_option = st.radio(
    "Choose what you need help with:",
    [
        "Answering Techniques",
        "Technical Preparation",
        "HR Interview Tips",
        "Common Mistakes"
    ],
    horizontal=True
)

st.sidebar.divider()
st.sidebar.markdown("### 📚 Preparation Includes")
st.sidebar.caption("✓ 5 Technical Questions")
st.sidebar.caption("✓ Detailed Answers")
st.sidebar.caption("✓ Concept Explanations")
st.sidebar.caption("✓ Additional Interview Tips")
st.sidebar.divider()
st.sidebar.caption("Created by Aafrin Banu ")
st.markdown(
    '<div class="section-heading">🚀 Start Your Preparation</div>',
    unsafe_allow_html=True
)
st.write(
    "Get customized interview questions, effective answers "
    "and additional preparation guidance."
)

col1, col2 = st.columns(2)
with col1:
    st.info(f"💼 **Role:** {role}")

with col2:
    st.info(f"📊 **Level:** {difficulty}")


st.write("")
key = st.secrets["groq_api_key"]
client = Groq(api_key=key)

if st.button("✨ Generate Interview Questions & Answers",
             use_container_width=True):

    prompt = f"""
    Act as an expert technical interviewer and interview coach
    with 10 years of experience.

    Job Role: {role}
    Difficulty Level: {difficulty}

    Generate exactly 5 important technical interview questions.

    For EACH question, provide:

    1. Interview Question:
    Write a realistic question relevant to the selected job role.

    2. Effective Answer:
    Give a technically accurate, detailed but easy-to-understand
    answer. Explain the concept clearly.

    3. Practical Example:
    Include a relevant real-world example or code example
    wherever appropriate.

    4. Interview Tip:
    Explain how a candidate should approach this question
    during an actual interview.

    After all 5 questions, provide:

    5. Additional Preparation Steps:
    - 3 important topics to study next.
    - 2 practical tasks to improve technical skills.
    - 3 common interview mistakes to avoid.
    - One final preparation tip.

    Use clear headings, numbered questions and readable formatting.
    Avoid unnecessary repetition.
    """

    try:

        with st.spinner(
            "🤖 AI is preparing questions, answers and interview tips..."
        ):

            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are an experienced technical interviewer "
                            "and professional interview coach. "
                            "Your answers must be accurate, practical "
                            "and easy to understand."
                        )
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7
            )

            output = response.choices[0].message.content

        st.success("Your interview preparation is ready!")

        st.markdown("## 📝 Interview Questions & Answers")

        st.markdown(output)

    except Exception as e:
        st.error(f"Something went wrong: {e}")
st.divider()

st.markdown(
    "<center style='color:#94a3b8; font-size:13px;'>"
    "AI Interview Assistant | Powered by Groq"
    "</center>",
    unsafe_allow_html=True
)
