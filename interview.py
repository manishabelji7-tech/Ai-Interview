
import streamlit as st

# =====================================================
# INTERVIEW ROOM FUNCTION
# =====================================================

def show_interview_page():

    # ---------------- SESSION STATE ----------------

    defaults = {
        "interview_started": False,
        "question_index": 0,
        "interview_paused": False,
        "interview_completed": False,
        "candidate_answer": "",
        "answers": [],
        "chat_messages": [],
        "interview_data": {}
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

    # ---------------- INTERVIEW CONFIG ----------------

    config = st.session_state.get("interview_config", {})

    interviewer = config.get("interviewer", "Alex (Male)")
    role = config.get("role", "Not selected")
    duration = config.get("duration", 15)
    resume_name = config.get("resume_name", None)

    if "Emma" in interviewer:
        ai_name = "Emma"
        ai_avatar = "👩‍💼"
        ai_image = "https://images.unsplash.com/photo-1551836022-d5d88e9218df?w=700"
        ai_description = "Professional AI Interviewer"
    else:
        ai_name = "Alex"
        ai_avatar = "👨‍💼"
        ai_image = "https://images.unsplash.com/photo-1560250097-0b93528c311a?w=700"
        ai_description = "Professional AI Interviewer"

    # ---------------- QUESTIONS ----------------

    questions = [
        "Tell me about yourself and your professional background.",
        "What are your biggest strengths and weaknesses?",
        "Why are you interested in this job role?",
        "Explain a challenging situation you have faced and how you handled it.",
        "What technical skills do you have related to this position?",
        "Where do you see yourself in the next five years?",
        "Why should we hire you?"
    ]

    if not st.session_state.chat_messages:
        st.session_state.chat_messages = [{
            "sender": ai_name,
            "message": "Hello! Welcome to your interview. Are you ready?"
        }]

    current_question = questions[
        min(st.session_state.question_index, len(questions) - 1)
    ]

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
        max-width: 1400px;
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    .room-header {
        background: white;
        padding: 20px 25px;
        border-radius: 16px;
        border: 1px solid #dbeafe;
        margin-bottom: 20px;
        box-shadow: 0 4px 15px rgba(37,99,235,.06);
    }

    .room-title {
        color: #155eef;
        font-size: 28px;
        font-weight: 800;
    }

    .interviewer-card {
        background: linear-gradient(145deg, #102b63, #2563eb);
        padding: 22px;
        border-radius: 20px;
        text-align: center;
        color: white;
        height: 470px;
        box-sizing: border-box;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        box-shadow: 0 8px 25px rgba(37,99,235,.18);
    }

    .interviewer-photo {
        width: 185px;
        height: 185px;
        border-radius: 50%;
        object-fit: cover;
        border: 5px solid white;
        margin: 15px auto;
    }

    .interviewer-name {
        font-size: 26px;
        font-weight: 800;
    }

    .interviewer-subtitle {
        color: #dbeafe;
        font-size: 14px;
    }

    .candidate-card {
        background: white;
        border: 1px solid #dbeafe;
        padding: 20px;
        border-radius: 20px;
        height: 470px;
        box-sizing: border-box;
        box-shadow: 0 5px 20px rgba(37,99,235,.06);
    }

    .section-heading {
        font-size: 21px;
        font-weight: 800;
        color: #155eef;
        margin-bottom: 15px;
    }

    .candidate-preview {
        background: #172554;
        height: 275px;
        border-radius: 15px;
        display: flex;
        align-items: center;
        justify-content: center;
        flex-direction: column;
        color: white;
        text-align: center;
        overflow: hidden;
    }

    .subtitle-card {
        background: #eff6ff;
        border: 1px solid #bfdbfe;
        border-radius: 12px;
        padding: 18px;
        color: #1e3a8a;
        font-size: 16px;
    }

    div.stButton > button {
        border-radius: 10px;
        font-weight: 600;
        min-height: 45px;
    }

    </style>
    """, unsafe_allow_html=True)

    # ---------------- HEADER ----------------

    st.markdown("""
    <div class="room-header">
        <div class="room-title">🤖 AI Interview Room</div>
        <p style="color:#64748b;margin:5px 0 0 0;">
            Your personal AI-powered interview experience
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ---------------- INTERVIEW DETAILS ----------------

    d1, d2, d3 = st.columns(3)

    with d1:
        st.metric("AI Interviewer", ai_name)

    with d2:
        st.metric("Job Position", role)

    with d3:
        st.metric("Duration", f"{duration} Minutes")

    st.markdown("---")

    # ---------------- START INTERVIEW ----------------

    if not st.session_state.interview_started:

        st.markdown("""
        <div style="text-align:center;padding:35px;">
            <h2 style="color:#155eef;">Welcome to Your Interview!</h2>
            <p style="color:#64748b;">
                Get comfortable and prepare yourself.
                Your AI interviewer is ready.
            </p>
        </div>
        """, unsafe_allow_html=True)

        if st.button("🎤 Start Interview", type="primary",
                     use_container_width=True):

            st.session_state.interview_started = True
            st.session_state.interview_paused = False

            st.session_state.question_index = 0
            st.session_state.answers = []

            st.session_state.chat_messages = [{
                "sender": ai_name,
                "message": questions[0]
            }]

            st.rerun()

        return

    # ---------------- PAUSE / RESUME ----------------

    if st.session_state.interview_paused:

        st.warning("⏸️ Your interview is currently paused.")

        if st.button("▶ Resume Interview", type="primary"):

            st.session_state.interview_paused = False
            st.rerun()

        return

    # ---------------- MAIN LAYOUT ----------------

    left_col, right_col = st.columns(
        [1, 1],
        gap="large"
    )

    # ---------------- LEFT: AI INTERVIEWER ----------------

    with left_col:

        st.markdown(f"""
        <div class="interviewer-card">

            <div style="color:#bfdbfe;font-size:13px;">
                ● AI INTERVIEWER
            </div>

            <img
                src="{ai_image}"
                class="interviewer-photo"
                onerror="this.style.display='none';"
                alt="AI Interviewer"
            />

            <div class="interviewer-name">{ai_name}</div>

            <div class="interviewer-subtitle">
                {ai_description}
            </div>

            <br>

            <div style="
                background:rgba(255,255,255,.15);
                padding:12px;
                border-radius:10px;
                width:90%;
            ">
                🎙️ Ready for your answer
            </div>

        </div>
        """, unsafe_allow_html=True)

    # ---------------- RIGHT: CANDIDATE VIDEO ----------------

    with right_col:

        st.markdown("""
        <div class="candidate-card">

            <div class="section-heading">
                👤 Candidate Video
            </div>

            <div class="candidate-preview">
                <div style="font-size:75px;">👤</div>
                <div style="font-size:16px;">
                    Candidate Camera Preview
                </div>
                <div style="font-size:12px;color:#bfdbfe;">
                    Camera capture available below
                </div>
            </div>

            <br>

        """, unsafe_allow_html=True)

        st.markdown(
            f'<div style="color:#64748b;font-size:13px;">'
            f'📄 Resume: {resume_name or "Not uploaded"}'
            f'</div></div>',
            unsafe_allow_html=True
        )

    # ---------------- INTERVIEW CONTROLS ----------------

    st.markdown("### 🎤 Interview Controls")

    mic_col, video_col = st.columns(2)

    with mic_col:

        st.markdown("**🎙️ Microphone**")

        audio_recording = st.audio_input(
            "Record your answer",
            key="candidate_audio"
        )

        if audio_recording:
            st.success("Audio recorded successfully!")
            st.audio(audio_recording)

    with video_col:

        st.markdown("**📷 Camera**")

        camera_image = st.camera_input(
            "Capture camera image",
            key="candidate_camera"
        )

        if camera_image:
            st.image(
                camera_image,
                caption="Candidate Camera",
                use_container_width=True
            )

    # ---------------- INTERVIEW CHAT ----------------

    st.markdown("---")
    st.markdown("### 💬 Interview Chat")

    with st.container(height=300, border=True):

        for msg in st.session_state.chat_messages:

            if msg["sender"] in ["Alex", "Emma"]:

                with st.chat_message("assistant", avatar=ai_avatar):
                    st.write(msg["message"])

            else:

                with st.chat_message("user", avatar="👤"):
                    st.write(msg["message"])

    with st.form("candidate_chat_form", clear_on_submit=True):

        user_message = st.text_input(
            "Your answer",
            placeholder="Type your answer here..."
        )

        send_button = st.form_submit_button(
            "Send Answer ➤",
            use_container_width=True
        )

        if send_button and user_message.strip():

            st.session_state.chat_messages.append({
                "sender": "Candidate",
                "message": user_message.strip()
            })

            st.session_state.answers.append(user_message.strip())

            st.rerun()

    # ---------------- LIVE SUBTITLES ----------------

    st.markdown("---")
    st.markdown("### 📝 Live Interview Subtitles")

    st.markdown(f"""
    <div class="subtitle-card">
        <b>🤖 {ai_name}:</b>
        <br><br>
        {current_question}
    </div>
    """, unsafe_allow_html=True)

    # ---------------- QUESTION NAVIGATION ----------------

    st.markdown("")

    question_number = st.session_state.question_index + 1

    st.markdown(
        f"**Question {question_number} of {len(questions)}**"
    )

    progress = question_number / len(questions)

    st.progress(progress)

    q1, q2, q3 = st.columns(3)

    with q1:

        if st.button("⏭ Next Question", use_container_width=True):

            if st.session_state.question_index < len(questions) - 1:

                st.session_state.question_index += 1

                next_question = questions[
                    st.session_state.question_index
                ]

                st.session_state.chat_messages.append({
                    "sender": ai_name,
                    "message": next_question
                })

                st.rerun()

            else:
                st.success("All interview questions completed!")

    with q2:

        if st.button("⏸ Pause", use_container_width=True):

            st.session_state.interview_paused = True
            st.rerun()

    with q3:

        if st.button("🏁 Finish Interview", use_container_width=True):

            st.session_state.interview_completed = True

            st.session_state.interview_data = {
                "questions": questions,
                "answers": st.session_state.answers,
                "transcript": st.session_state.chat_messages,
                "rating": 0,
                "feedback": ""
            }

            st.session_state.page = "Review"
            st.rerun()

    # ---------------- FOOTER ----------------

    st.markdown("""
    <br>
    <div style="
        text-align:center;
        color:#64748b;
        padding:15px;
    ">
        🤖 AI Interviewer | Practice Today, Succeed Tomorrow.
    </div>
    """, unsafe_allow_html=True)
