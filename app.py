import streamlit as st
from groq import Groq

# PAGE CONFIGURATION
st.set_page_config(
    page_title="AI Interview Assistant",
    page_icon="🎯",
    layout="wide"
)

# CUSTOM CSS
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

[data-testid="stSidebar"] {
    border-right: 1px solid #e5e7eb;
}

.stSelectbox label,
.stRadio label {
    font-weight: 600;
    color: #334155;
}

/* Button visibility */
.stButton > button {
    background-color: #2563eb !important;
    color: white !important;
    border: 1px solid #2563eb !important;
    border-radius: 8px;
    font-weight: 600;
}

.stButton > button p,
.stButton > button span {
    color: white !important;
}

.stButton > button:hover {
    background-color: #1d4ed8 !important;
    color: white !important;
}

.section-heading {
    font-size: 21px;
    font-weight: 700;
    color: #1e293b;
}

/* Reduce navigation button size */
.stButton > button {
    min-height: 38px !important;
    padding: 5px 10px !important;
    font-size: 14px !important;
    border-radius: 7px !important;
}
</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown(
    '<div class="main-title">🎯 AI INTERVIEW ASSISTANT</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Prepare smarter. Practice better. Perform confidently.</div>',
    unsafe_allow_html=True
)

st.divider()


# SIDEBAR SETTINGS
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

st.sidebar.divider()
st.sidebar.markdown("### 📚 Preparation Includes")
st.sidebar.caption("✓ Technical Questions")
st.sidebar.caption("✓ Detailed Answers")
st.sidebar.caption("✓ Practical Examples")
st.sidebar.caption("✓ Extra Interview Tips")

st.sidebar.divider()
st.sidebar.caption("Created by Senzen")


# GROQ CLIENT
key = st.secrets["groq_api_key"]
client = Groq(api_key=key)


# SESSION STATE
if "interview_output" not in st.session_state:
    st.session_state.interview_output = ""

if "tips_output" not in st.session_state:
    st.session_state.tips_output = ""


# MAIN PAGE - TWO COLUMNS
left_col, right_col = st.columns([1.3, 1])


# LEFT SIDE - INTERVIEW QUESTIONS
with left_col:

    st.markdown(
        '<div class="section-heading">🚀 Interview Preparation</div>',
        unsafe_allow_html=True
    )

    st.write("Generate technical interview questions with effective answers.")

    st.info(f"💼 **Role:** {role}  \n📊 **Level:** {difficulty}")

    if st.button(
        "✨ Generate Questions & Answers",
        use_container_width=True
    ):

        prompt = f"""
        Act as an expert technical interviewer with 10 years of experience.

        Job Role: {role}
        Difficulty: {difficulty}

        Generate exactly 5 important technical interview questions.

        For each question provide:

        1. Interview Question
        2. Detailed and technically accurate Answer
        3. Practical Example or Code Example
        4. Interview Tip

        After all 5 questions provide:
        - 3 important topics to study.
        - 2 practical tasks to practise.
        - 3 common interview mistakes to avoid.
        - One final preparation tip.

        Keep answers clear, useful and easy to understand.
        """

        try:
            with st.spinner("🤖 Generating interview questions and answers..."):

                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are an experienced technical interviewer and interview coach."
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    temperature=0.7
                )

                st.session_state.interview_output = (
                    response.choices[0].message.content
                )

            st.success("Interview preparation completed!")

        except Exception as e:
            st.error(f"Error: {e}")

    # DISPLAY INTERVIEW OUTPUT
    if st.session_state.interview_output:
        st.divider()
        st.markdown("### 📝 Interview Questions & Answers")
        st.markdown(st.session_state.interview_output)


# RIGHT SIDE - EXTRA TIPS
with right_col:

    st.markdown(
        '<div class="section-heading">💡 Extra Interview Tips</div>',
        unsafe_allow_html=True
    )

    st.write("Get additional guidance for your interview.")

    tip_option = st.radio(
        "Select a topic:",
        [
            "Answering Techniques",
            "Technical Preparation",
            "HR Interview Tips",
            "Common Mistakes"
        ],
        key="tip_selection"
    )

    if st.button(
        "💡 Generate Extra Tips",
        use_container_width=True
    ):

        tip_prompt = f"""
        Act as a professional interview coach.

        The candidate is preparing for a {role} interview.
        Difficulty Level: {difficulty}

        Topic: {tip_option}

        Provide:
        1. Five practical tips about this topic.
        2. A simple example for each tip.
        3. One real interview situation.
        4. Three actionable steps the candidate can follow.

        Make the guidance specific to the selected job role.
        Keep it clear and practical.
        """

        try:
            with st.spinner("💡 Preparing your extra tips..."):

                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a professional interview preparation coach."
                        },
                        {
                            "role": "user",
                            "content": tip_prompt
                        }
                    ],
                    temperature=0.7
                )

                st.session_state.tips_output = (
                    response.choices[0].message.content
                )

            st.success("Extra tips generated!")

        except Exception as e:
            st.error(f"Error: {e}")

    # DISPLAY EXTRA TIPS
    if st.session_state.tips_output:
        st.divider()
        st.markdown("### 📌 Your Extra Tips")
        st.markdown(st.session_state.tips_output)


# FOOTER
st.divider()

st.markdown(
    "<center style='color:#94a3b8; font-size:13px;'>"
    "AI Interview Assistant | Powered by Groq"
    "</center>",
    unsafe_allow_html=True
)
