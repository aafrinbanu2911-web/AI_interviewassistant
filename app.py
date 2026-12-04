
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

/* Header */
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

/* Sidebar */
[data-testid="stSidebar"] {
    border-right: 1px solid #e5e7eb;
}

/* Labels */
.stSelectbox label,
.stRadio label {
    font-weight: 600;
    color: #334155;
}

/* All buttons */
.stButton > button {
    background-color: #2563eb !important;
    color: #ffffff !important;
    border: 1px solid #2563eb !important;
    border-radius: 8px;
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

/* Home navigation cards */
div.stButton > button[kind="secondary"] {
    min-height: 160px;
    white-space: pre-wrap;
    font-size: 18px;
    font-weight: 650;
    border-radius: 12px;
}

/* Section heading */
.section-heading {
    font-size: 21px;
    font-weight: 700;
    color: #1e293b;
}

</style>
""", unsafe_allow_html=True)


# SESSION STATE
if "page" not in st.session_state:
    st.session_state.page = "home"

if "interview_output" not in st.session_state:
    st.session_state.interview_output = ""

if "tips_output" not in st.session_state:
    st.session_state.tips_output = ""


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


# ==================================
# HOME PAGE
# ==================================

if st.session_state.page == "home":

    st.markdown(
        '<div class="section-heading">✨ Choose Your Preparation</div>',
        unsafe_allow_html=True
    )

    st.write("Select a section to get started.")

    col1, col2 = st.columns(2, gap="large")

    with col1:

        if st.button(
            "📝\n\nInterview Questions\n\nGenerate questions and effective answers",
            use_container_width=True,
            key="interview_navigation"
        ):

            st.session_state.page = "interview"
            st.rerun()

    with col2:

        if st.button(
            "💡\n\nExtra Tips\n\nGet additional interview guidance",
            use_container_width=True,
            key="tips_navigation"
        ):

            st.session_state.page = "tips"
            st.rerun()


# ==================================
# INTERVIEW QUESTIONS PAGE
# ==================================

elif st.session_state.page == "interview":

    if st.button("← Back to Home"):
        st.session_state.page = "home"
        st.rerun()

    st.markdown("## 📝 Interview Questions & Answers")

    st.write(
        "Generate technical questions with detailed answers "
        "and practical examples."
    )

    st.info(f"💼 **Role:** {role}  \n📊 **Level:** {difficulty}")

    if st.button(
        "✨ Generate Questions & Answers",
        use_container_width=True
    ):

        prompt = f"""
        Act as an expert technical interviewer with 10 years
        of professional experience.

        Job Role: {role}
        Difficulty Level: {difficulty}

        Generate exactly 5 important technical interview questions.

        For EACH question provide:

        1. Interview Question:
        Write a realistic technical interview question.

        2. Effective Answer:
        Give a technically accurate, detailed but easy-to-understand
        answer. Explain the concept clearly.

        3. Practical Example:
        Include a relevant real-world example or code example
        wherever appropriate.

        4. Interview Tip:
        Explain how the candidate should approach this question.

        AFTER THE 5 QUESTIONS, PROVIDE:

        5. Additional Preparation Steps:
        - 3 important topics to study next.
        - 2 practical tasks to improve technical skills.
        - 3 common interview mistakes to avoid.
        - One final preparation tip.

        Use clear headings and numbered questions.
        Avoid unnecessary repetition.
        """

        try:

            with st.spinner(
                "🤖 AI is preparing your interview questions and answers..."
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

                st.session_state.interview_output = (
                    response.choices[0].message.content
                )

            st.success("Interview preparation completed!")

        except Exception as e:
            st.error(f"Something went wrong: {e}")

    # DISPLAY INTERVIEW RESULTS
    if st.session_state.interview_output:

        st.divider()

        st.markdown("### 📋 Your Interview Preparation")

        st.markdown(st.session_state.interview_output)


# ==================================
# EXTRA TIPS PAGE
# ==================================

elif st.session_state.page == "tips":

    if st.button("← Back to Home"):
        st.session_state.page = "home"
        st.rerun()

    st.markdown("## 💡 Extra Interview Tips")

    st.write(
        "Choose a topic to receive additional interview guidance."
    )

    st.info(f"💼 **Selected Role:** {role}")

    # RADIO OPTIONS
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

    st.divider()

    # GENERATE EXTRA TIPS
    if st.button(
        "💡 Generate Extra Tips",
        use_container_width=True
    ):

        tip_prompt = f"""
        Act as a professional interview coach.

        Job Role: {role}
        Difficulty Level: {difficulty}

        Selected Topic: {tip_option}

        Provide:

        1. Five practical and useful tips about this topic.
        2. A simple example for each tip.
        3. One realistic interview situation.
        4. Three actionable steps the candidate can follow.

        Make the guidance specific to the selected job role.
        Keep it clear, practical and easy to understand.
        Avoid generic advice.
        """

        try:

            with st.spinner(
                "💡 AI is preparing your extra interview tips..."
            ):

                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are a professional interview preparation "
                                "coach who provides practical guidance."
                            )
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

            st.success("Extra tips generated successfully!")

        except Exception as e:
            st.error(f"Something went wrong: {e}")


    if st.session_state.tips_output:

        st.divider()

        st.markdown("### 📌 Your Extra Tips")

        st.markdown(st.session_state.tips_output)


st.divider()

st.markdown(
    "<center style='color:#94a3b8; font-size:13px;'>"
    "AI Interview Assistant | Powered by Groq"
    "</center>",
    unsafe_allow_html=True
)
