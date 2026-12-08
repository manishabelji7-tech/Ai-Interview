
import streamlit as st


def show_setup_page():

    # -------- PAGE TITLE --------

    st.markdown(
        '<div class="section-title">Prepare for Your Interview</div>',
        unsafe_allow_html=True
    )

    st.write(
        "Customize your interview experience before getting started."
    )

    st.divider()

    # -------- SELECT AI INTERVIEWER --------

    st.subheader("1. Choose Your AI Interviewer")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card">
            <h2 style="text-align:center;">👨‍💼</h2>
            <h3 style="text-align:center;color:#2563eb;">
                Alex - Male
            </h3>
            <p style="text-align:center;">
                Friendly • Calm • Supportive
            </p>
            <p>
                Alex creates a comfortable environment.
                He is patient, explains questions clearly
                and encourages beginners.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <h2 style="text-align:center;">👩‍💼</h2>
            <h3 style="text-align:center;color:#2563eb;">
                Emma - Female
            </h3>
            <p style="text-align:center;">
                Confident • Professional • Encouraging
            </p>
            <p>
                Emma maintains a professional atmosphere.
                She focuses on clear answers, detailed
                explanations and confidence.
            </p>
        </div>
        """, unsafe_allow_html=True)

    interviewer = st.radio(
        "Select your interviewer:",
        ["Alex (Male)", "Emma (Female)"],
        horizontal=True,
        key="interviewer"
    )

    if interviewer == "Alex (Male)":
        st.info(
            "👨‍💼 Alex selected: Friendly and supportive interview style."
        )
    else:
        st.info(
            "👩‍💼 Emma selected: Professional and encouraging interview style."
        )

    st.divider()

    # -------- SELECT JOB ROLE --------

    st.subheader("2. Select Your Job Role")

    it_roles = [
        "Python Developer",
        "Java Developer",
        "C++ Developer",
        "Full Stack Developer",
        "Frontend Developer",
        "Backend Developer",
        "Software Developer",
        "Data Analyst",
        "Data Scientist",
        "AI/ML Engineer",
        "Machine Learning Engineer",
        "Cybersecurity Analyst",
        "Cloud Engineer",
        "DevOps Engineer",
        "Database Administrator",
        "Software Tester / QA Engineer",
        "UI/UX Designer",
        "Network Engineer",
        "Web Developer"
    ]

    engineering_roles = [
        "Mechanical Engineer",
        "Civil Engineer",
        "Electrical Engineer",
        "Electronics Engineer",
        "Computer Engineer",
        "Chemical Engineer",
        "Automobile Engineer",
        "Aerospace Engineer",
        "Industrial Engineer",
        "Biomedical Engineer",
        "Environmental Engineer",
        "Mechatronics Engineer"
    ]

    all_roles = (
        ["IT & SOFTWARE ROLES"]
        + it_roles
        + ["ENGINEERING ROLES"]
        + engineering_roles
    )

    role = st.selectbox(
        "Choose your desired position:",
        all_roles,
        index=None,
        placeholder="Search or select a job role..."
    )

    st.divider()

    # -------- INTERVIEW DURATION --------

    st.subheader("3. Choose Interview Duration")

    duration_option = st.radio(
        "Select your preferred time:",
        [
            "5 Minutes",
            "10 Minutes",
            "15 Minutes",
            "20 Minutes",
            "30 Minutes",
            "Custom Time"
        ],
        horizontal=True
    )

    if duration_option == "Custom Time":

        duration = st.number_input(
            "Enter custom duration (minutes):",
            min_value=1,
            max_value=180,
            value=25,
            step=5
        )

    else:
        duration = int(duration_option.split()[0])

    st.info(
        f"⏱️ Your selected interview duration: {duration} minutes"
    )

    st.divider()

    # -------- RESUME UPLOAD --------

    resume_col, upload_col = st.columns([5, 1])

    with resume_col:
        st.markdown("""
        <div class="setup-label" style="padding-top:8px;">
            📄 Upload Your Resume
        </div>
        """, unsafe_allow_html=True)

    with upload_col:
        st.markdown("""
        <div style="text-align:right;font-size:25px;">
            📤
        </div>
        """, unsafe_allow_html=True)

    resume_file = st.file_uploader(
        "Upload Resume",
        type=["pdf", "jpg", "jpeg", "png", "doc", "docx"],
        label_visibility="collapsed",
        key="setup_resume"
    )

    if resume_file is not None:
        st.success(f"✅ {resume_file.name}")

    st.divider()

    # -------- START INTERVIEW --------

    st.subheader("4. Ready to Start?")

    st.write(
        "Check your selected interviewer, job role and duration."
    )

    if st.button(
        "🚀 Start Interview",
        type="primary",
        use_container_width=True
    ):

        if role is None or role not in it_roles + engineering_roles:

            st.error("Please select a valid job role first.")

        else:

            st.session_state.interview_config = {
                "interviewer": interviewer,
                "category": (
                    "IT & SOFTWARE"
                    if role in it_roles
                    else "ENGINEERING"
                ),
                "role": role,
                "duration": duration
            }

            if resume_file is not None:

                st.session_state.resume_name = resume_file.name

                st.session_state.resume_data = (
                    resume_file.getvalue()
                )

            else:

                st.session_state.resume_name = None
                st.session_state.resume_data = None

            st.session_state.page = "Interview"

            st.rerun()
