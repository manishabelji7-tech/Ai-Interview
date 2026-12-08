
import streamlit as st
import os
from dotenv import load_dotenv
from setup import show_setup_page
from interview import show_interview_page
from review import show_review_page

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Interviewer",
    page_icon="🤖",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

if "page" not in st.session_state:
    st.session_state.page = "Home"


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(120deg, #eaf4ff, #ffffff);
    color: #111827;
}

header, footer {
    visibility: hidden;
}

.block-container {
    padding-top: 1rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

/* Navigation */

.nav-title {
    font-size: 25px;
    font-weight: 800;
    color: #155eef;
}

/* Buttons */

.stButton > button {
    border-radius: 12px;
    border: 1px solid #2563eb;
    background-color: white;
    color: #155eef;
    font-weight: 600;
    transition: 0.3s;
}

.stButton > button:hover {
    background-color: #2563eb;
    color: white;
    transform: translateY(-3px);
}

/* Main heading */

.main-title {
    font-size: 48px;
    font-weight: 800;
    color: #111827;
    line-height: 1.2;
}

.blue-text {
    color: #2563eb;
}

.description {
    font-size: 18px;
    color: #4b5563;
    line-height: 1.8;
}

/* Cartoon animation */

.robot {
    font-size: 150px;
    text-align: center;
    animation: float 3s ease-in-out infinite;
}

@keyframes float {
    0% {transform: translateY(0px);}
    50% {transform: translateY(-20px);}
    100% {transform: translateY(0px);}
}

/* Cards */

.info-card {
    background: white;
    padding: 25px;
    border-radius: 18px;
    border: 1px solid #dbeafe;
    box-shadow: 0px 5px 20px rgba(37,99,235,0.07);
    transition: 0.3s;
    min-height: 150px;
}

.info-card:hover {
    transform: translateY(-7px);
    box-shadow: 0px 10px 25px rgba(37,99,235,0.15);
}

.info-card h3 {
    color: #155eef;
}

.info-card p {
    color: #4b5563;
    line-height: 1.6;
}

.section-title {
    color: #111827;
    font-size: 30px;
    font-weight: 750;
    text-align: center;
}

hr {
    border-color: #dbeafe;
}

</style>
""", unsafe_allow_html=True)


# ---------------- NAVIGATION BAR ----------------

logo, home, about, settings, help_col = st.columns(
    [3, 1, 1, 1, 1]
)


with logo:
    st.markdown(
        '<div class="nav-title">🤖 AI Interviewer</div>',
        unsafe_allow_html=True
    )

with home:
    if st.button("Home", use_container_width=True):
        st.session_state.page = "Home"
        st.rerun()

with about:
    if st.button("About", use_container_width=True):
        st.session_state.page = "About"
        st.rerun()

with settings:
    if st.button("Settings", use_container_width=True):
        st.session_state.page = "Settings"
        st.rerun()

with help_col:
    if st.button("Help", use_container_width=True):
        st.session_state.page = "Help"
        st.rerun()
    elif st.session_state.page == "Review":
        if "page" not in st.session_state:
            st.session_state.page = "Home"

if st.session_state.page == "Home":
    st.title("AI Interviewer")
    
    if st.button("Start Interview"):
        st.session_state.page = "Setup"
        

elif st.session_state.page == "Interview":
    show_interview_page()

elif st.session_state.page == "Review":
        show_review_page()
st.divider()



# ---------------- HOME PAGE ----------------

if st.session_state.page == "Home":

    left, right = st.columns([1.3, 1])

    with left:

        st.markdown("""
        <br>
        <p style="color:#2563eb;font-weight:bold;">
        ✨ YOUR PERSONAL AI INTERVIEW PARTNER
        </p>

        <div class="main-title">
        Prepare Better.<br>
        Speak Confidently.<br>
        <span class="blue-text">Get Hired!</span>
        </div>

        <br>

        <div class="description">
        Practice your interview skills with AI.
        Answer smart questions, improve your confidence
        and get personalized feedback to prepare for
        your dream job.
        </div>
        <br>
        """, unsafe_allow_html=True)

        if st.button(
            "🚀 Start Interview",
            type="primary",
            use_container_width=True
        ):
            st.session_state.page = "Setup"
            st.rerun()

        st.markdown(
            '<p style="color:#64748b;font-size:14px;">'
            'Practice • Learn • Improve • Succeed'
            '</p>',
            unsafe_allow_html=True
        )

    with right:

        st.markdown("""
        <div class="robot">
        🤖
        </div>

        <div style="
        text-align:center;
        color:#155eef;
        font-size:22px;
        font-weight:bold;">
        Hello! I am your AI Assistant
        </div>

        <div style="
        text-align:center;
        color:#4b5563;
        font-size:15px;">
        Let's prepare you for your next interview!
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    # HOW IT WORKS

    st.markdown(
        '<div class="section-title">How It Works</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p style="text-align:center;color:#64748b;">'
        'Follow these simple steps to improve your interview skills.'
        '</p>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.markdown("""
        <div class="info-card">
        <h3>👤 Step 01</h3>
        <h4>Enter Details</h4>
        <p>Enter your name, job role and experience.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="info-card">
        <h3>💬 Step 02</h3>
        <h4>Answer Questions</h4>
        <p>Practice interview questions generated for your role.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="info-card">
        <h3>🧠 Step 03</h3>
        <h4>Get Feedback</h4>
        <p>Receive feedback and understand your mistakes.</p>
        </div>
        """, unsafe_allow_html=True)

    with c4:
        st.markdown("""
        <div class="info-card">
        <h3>📈 Step 04</h3>
        <h4>Improve Skills</h4>
        <p>Track your progress and build confidence.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div style="
    text-align:center;
    padding:20px;
    color:#64748b;
    background:white;
    border-radius:15px;">
    © 2026 AI Interviewer | Practice Today, Succeed Tomorrow.
    </div>
    """, unsafe_allow_html=True)


# ---------------- SETUP PAGE ----------------

elif st.session_state.page == "Setup":

    show_setup_page()


# ---------------- INTERVIEW PAGE ----------------

elif st.session_state.page == "Interview":

    st.title("🎤 Your Interview")
    st.write("Your interview configuration is ready.")

    if st.button("⬅ Back to Setup"):
        st.session_state.page = "Setup"
        st.rerun()


# ---------------- ABOUT PAGE ----------------

elif st.session_state.page == "About":

    st.title("About AI Interviewer")

    st.write(
        "AI Interviewer is a platform designed to help "
        "students and job seekers practice interviews "
        "and improve their confidence."
    )


# ---------------- SETTINGS PAGE ----------------

elif st.session_state.page == "Settings":

    st.title("Settings ⚙️")
    st.write("Website preferences will be available here.")


# ---------------- HELP PAGE ----------------

elif st.session_state.page == "Help":

    st.title("Help & Support")
    st.write(
        "Need help? Learn how to use the AI Interviewer platform."
    )
