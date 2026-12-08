import plotly.graph_objects as go

import streamlit as st
import pandas as pd

def show_review_page():

    # ==========================================
    # GET INTERVIEW DATA
    # ==========================================
    import streamlit as st

def show_review_page():

    st.title("Interview Review")

    data = st.session_state.get("interview_data", {})

    st.write("Interview Summary")

    st.write("Rating:", data.get("rating", "Not available"))

    st.write("Feedback:", data.get("feedback", "Not available"))

    st.write("Transcript:", data.get("transcript", "Not available"))
    review = st.session_state.get("interview_review", {})
    config = review.get("config", {})
    conversation = review.get("conversation", [])

    ai_name = config.get("interviewer", "AI Interviewer")
    role = config.get("role", "Not specified")
    duration = config.get("duration", 0)
    resume_name = config.get("resume_name", "Not uploaded")

    answers = [
        msg["message"] for msg in conversation
        if msg.get("sender") == "Candidate"
    ]

    questions = [
        msg["message"] for msg in conversation
        if msg.get("sender") == ai_name.split()[0]
        and not msg["message"].startswith("Hello!")
    ]

    total_answers = len(answers)
    total_questions = len(questions)
    total_words = sum(len(a.split()) for a in answers)

    # ==========================================
    # CUSTOM DESIGN
    # ==========================================

    st.markdown("""
    <style>

    .stApp {
        background: linear-gradient(120deg,#eaf4ff,#ffffff);
        color: #111827;
    }

    header, footer {
        visibility: hidden;
    }

    .block-container {
        max-width: 1300px;
        padding-top: 1.5rem;
    }

    .review-header {
        background: white;
        padding: 25px;
        border-radius: 18px;
        border: 1px solid #dbeafe;
        box-shadow: 0 5px 20px rgba(37,99,235,.06);
        margin-bottom: 22px;
    }

    .review-title {
        font-size: 32px;
        font-weight: 800;
        color: #155eef;
    }

    .review-subtitle {
        color: #64748b;
        font-size: 15px;
    }

    .review-card {
        background: white;
        border: 1px solid #dbeafe;
        border-radius: 16px;
        padding: 20px;
        margin-bottom: 15px;
        box-shadow: 0 4px 15px rgba(37,99,235,.05);
    }

    .review-heading {
        font-size: 22px;
        font-weight: 800;
        color: #155eef;
        margin-bottom: 12px;
    }

    .question-card {
        background: #eff6ff;
        border-left: 4px solid #2563eb;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        color: #1e293b;
    }

    .answer-card {
        background: #f8fafc;
        border-left: 4px solid #16a34a;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
        color: #334155;
    }

    .advice-card {
        background: #eff6ff;
        border: 1px solid #bfdbfe;
        padding: 17px;
        border-radius: 12px;
        margin-bottom: 10px;
    }

    </style>
    """, unsafe_allow_html=True)

    # ==========================================
    # HEADER
    # ==========================================

    st.markdown("""
    <div class="review-header">

        <div class="review-title">
            📊 Interview Performance Review
        </div>

        <div class="review-subtitle">
            Your interview summary, performance and improvement report
        </div>

    </div>
    """, unsafe_allow_html=True)

    st.success("🎉 Your interview session has been completed!")

    # ==========================================
    # INTERVIEW SUMMARY
    # ==========================================

    st.markdown(
        '<div class="review-heading">📋 Interview Summary</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Questions Asked", total_questions)

    with c2:
        st.metric("Answers Given", total_answers)

    with c3:
        st.metric("Total Words", total_words)

    with c4:
        st.metric("Duration", f"{duration} min")

    with st.container(border=True):

        st.markdown("**Interview Details**")

        st.write("AI Interviewer:", ai_name)
        st.write("Job Position:", role)
        st.write("Resume:", resume_name)

    # ==========================================
    # OVERALL RATING
    # ==========================================

    st.markdown("---")

    st.markdown(
        '<div class="review-heading">⭐ Overall Performance Rating</div>',
        unsafe_allow_html=True
    )

    scores = review.get("scores")

    if scores:

        overall = scores.get("overall")

        if overall is not None:
            st.metric("Overall Score", f"{overall}/100")

        skill_names = [
            "Communication",
            "Technical Knowledge",
            "Confidence",
            "Problem Solving",
            "Answer Clarity"
        ]

        available_scores = {
            name: scores[name]
            for name in skill_names
            if name in scores
        }

        if available_scores:
            score_df = pd.DataFrame({
                "Skill": list(available_scores.keys()),
                "Score": list(available_scores.values())
            }).set_index("Skill")

            st.bar_chart(score_df, y="Score")

    else:

        st.info(
            "⏳ AI evaluation is pending. "
            "Your actual ratings will appear here after "
            "the evaluation engine is connected."
        )

        st.write("**Evaluation categories:**")

        categories = [
            "Communication",
            "Technical Knowledge",
            "Confidence",
            "Problem Solving",
            "Answer Clarity"
        ]

        for category in categories:
            st.write("•", category)

    # ==========================================
    # PERFORMANCE GRAPH
    # ==========================================

    st.markdown("---")

    st.markdown(
        '<div class="review-heading">📈 Answer Performance Graph</div>',
        unsafe_allow_html=True
    )

    if answers:

        word_counts = [
            len(answer.split()) for answer in answers
        ]

        graph_df = pd.DataFrame({
            "Answer": [
                f"Answer {i+1}"
                for i in range(len(word_counts))
            ],
            "Word Count": word_counts
        }).set_index("Answer")

        st.bar_chart(graph_df, y="Word Count")

        st.caption(
            "This graph shows the number of words in each answer. "
            "It is not an accuracy or quality score."
        )

    else:
        st.warning("No written answers were recorded.")

    # ==========================================
    # TOP INTERVIEW QUESTIONS
    # ==========================================

    st.markdown("---")

    st.markdown(
        '<div class="review-heading">🔥 Important Interview Questions</div>',
        unsafe_allow_html=True
    )

    if questions:

        for i, question in enumerate(questions, 1):

            st.markdown(
                f"""
                <div class="question-card">
                    <b>Question {i}</b><br>
                    {question}
                </div>
                """,
                unsafe_allow_html=True
            )

    else:
        st.info("No interview questions were recorded.")

    # ==========================================
    # PERSONAL ADVICE
    # ==========================================

    st.markdown("---")

    st.markdown(
        '<div class="review-heading">💡 Personal Improvement Advice</div>',
        unsafe_allow_html=True
    )

    advice = [
        (
            "🎤 Communication",
            "Practice explaining your answers clearly and naturally."
        ),
        (
            "💻 Technical Knowledge",
            "Revise important concepts related to your selected job role."
        ),
        (
            "🧠 Confidence",
            "Practice speaking aloud and avoid rushing your answers."
        ),
        (
            "⭐ Practical Examples",
            "Use real-life examples to explain your skills and experience."
        ),
        (
            "📚 Interview Preparation",
            "Practice common interview questions regularly."
        )
    ]

    for heading, message in advice:

        st.markdown(
            f"""
            <div class="advice-card">
                <b>{heading}</b><br>
                {message}
            </div>
            """,
            unsafe_allow_html=True
        )

    # ==========================================
    # COMPLETE CONVERSATION
    # ==========================================

    st.markdown("---")

    st.markdown(
        '<div class="review-heading">💬 Complete Interview Conversation</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Full record of the messages saved during your interview."
    )

    if conversation:

        with st.container(height=450, border=True):

            for msg in conversation:

                sender = msg.get("sender", "Unknown")
                message = msg.get("message", "")

                if sender == "Candidate":

                    with st.chat_message("user", avatar="👤"):
                        st.write(message)

                else:

                    with st.chat_message("assistant", avatar="🤖"):
                        st.write(message)

        transcript = "\n\n".join(
            f"{msg.get('sender', 'Unknown')}: "
            f"{msg.get('message', '')}"
            for msg in conversation
        )

        st.download_button(
            "📥 Download Interview Transcript",
            data=transcript,
            file_name="interview_transcript.txt",
            mime="text/plain",
            use_container_width=True
        )

    else:
        st.warning("No conversation history available.")

    # ==========================================
    # PROGRESS TRACKING
    # ==========================================

    st.markdown("---")

    st.markdown(
        '<div class="review-heading">🚀 Your Interview Progress</div>',
        unsafe_allow_html=True
    )

    history = st.session_state.get("interview_history", [])

    if history:

        progress_df = pd.DataFrame(history)

        if "score" in progress_df.columns:
            progress_df["Interview"] = [
                f"Interview {i+1}"
                for i in range(len(progress_df))
            ]

            progress_df = progress_df.set_index("Interview")

            st.line_chart(progress_df, y="score")

            st.caption(
                "Scores from completed interviews. "
                "Progress tracking requires actual AI evaluation."
            )

    else:

        st.info(
            "Your progress graph will develop as you complete "
            "more interviews and receive evaluated scores."
        )

    # ==========================================
    # BOTTOM BUTTONS
    # ==========================================

    st.markdown("---")

    b1, b2 = st.columns(2)

    with b1:

        if st.button(
            "🔄 Practice Again",
            use_container_width=True
        ):

            st.session_state.interview_started = False
            st.session_state.interview_paused = False
            st.session_state.question_index = 0

            st.session_state.page = "Setup"
            st.rerun()

    with b2:

        if st.button(
            "🏠 Back to Home",
            use_container_width=True
        ):

            st.session_state.page = "Home"
            st.rerun()

    st.markdown("""
    <div style="
        text-align:center;
        color:#64748b;
        padding:20px;
    ">
        🤖 AI Interviewer | Keep Learning, Keep Improving!
    </div>
    """, unsafe_allow_html=True)
