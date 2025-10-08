import streamlit as st
from models.models import Job, Candidate
from dao.job_dao import JobDAO
from dao.candidate_dao import CandidateDAO
from services.analyzer_service import AnalyzerService

# ----------------- PAGE CONFIG -----------------
st.set_page_config(
    page_title="Automated Resume Analyzer",
    layout="centered",
    initial_sidebar_state="auto"
)

# Custom CSS for light blue theme and center heading
st.markdown(
    """
    <style>
    body {
        background-color: #e6f2ff;  /* Light blue background */
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }

    /* Center heading */
    .center {
        text-align: center;
        font-size: 36px;
        font-weight: bold;
        color: #003366;
        margin-bottom: 30px;
    }

    /* Buttons style */
    .stButton>button {
        background-color: #4da6ff;
        color: white;
        height: 3em;
        width: 100%;
        border-radius: 12px;
        border: None;
        font-size: 16px;
        font-weight: bold;
        transition: background-color 0.3s ease;
    }

    .stButton>button:hover {
        background-color: #3399ff;
        color: #fff;
        cursor: pointer;
    }

    /* Input fields style */
    .stTextInput>div>div>input {
        height: 2.8em;
        border-radius: 8px;
        border: 1px solid #b3d1ff;
        padding: 0 10px;
    }

    /* Tabs style */
    .stTabs [role="tab"] {
        background-color: #cce0ff;
        border-radius: 8px 8px 0 0;
        font-weight: bold;
        color: #003366;
        padding: 8px 12px;
        margin-right: 4px;
    }

    .stTabs [role="tab"]:hover {
        background-color: #99ccff;
        color: #001a33;
        cursor: pointer;
    }

    /* Form container */
    .stForm {
        background-color: #f2f9ff;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0px 0px 10px rgba(0,0,0,0.1);
    }

    /* Center container content */
    .main-container {
        max-width: 700px;
        margin-left: auto;
        margin-right: auto;
        padding: 20px;
    }
    </style>
    """,
    unsafe_allow_html=True
)


st.markdown("<h1 class='center'>Automated Resume Analyzer📋</h1>", unsafe_allow_html=True)
st.write("---")

# ----------------- MAIN HOME -----------------
role = st.radio("Select Role", ["Recruiter", "Candidate"], horizontal=True)

# ----------------- RECRUITER -----------------
if role == "Recruiter":
    st.subheader("Recruiter Login / Register")

    action = st.radio("Action", ["Login", "Register"], horizontal=True)

    # Session state for recruiter login
    if "recruiter_logged_in" not in st.session_state:
        st.session_state.recruiter_logged_in = False

    username = st.text_input("Username", key="recruiter_username")
    password = st.text_input("Password", type="password", key="recruiter_password")

    if action == "Register":
        if st.button("Register", key="register_btn"):
            if username and password:
                st.success("✅ Registered successfully! Now you can login.")
            else:
                st.warning("⚠️ Enter both username and password.")

    elif action == "Login":
        if st.button("Login", key="login_btn") or st.session_state.recruiter_logged_in:
            if username and password:
                st.session_state.recruiter_logged_in = True
                st.success(f"✅ Logged in as {username}")

                # ---------- RECRUITER TABS ----------
                tab1, tab2, tab3 = st.tabs(["Add Job", "View Top Candidates", "View All Jobs"])

                # --- Add Job ---
                with tab1:
                    st.subheader("Add a New Job")
                    with st.form("add_job_form", clear_on_submit=True):
                        job_title = st.text_input("Job Title")
                        required_skills = st.text_input("Required Skills (comma-separated)")
                        submit_job = st.form_submit_button("Add Job")
                        if submit_job:
                            if job_title and required_skills:
                                skills_list = [s.strip() for s in required_skills.split(",")]
                                job = Job(job_title=job_title.strip(), required_skills=skills_list)
                                JobDAO.add_job(job)
                                st.success(f"Job '{job_title}' added successfully!")
                            else:
                                st.warning("⚠️ Enter job title and skills.")

                # --- View Top Candidates ---
                with tab2:
                    st.subheader("Top Candidates for a Job")
                    jobs = JobDAO.get_all_jobs()
                    if jobs:
                        job_titles = [j['job_title'] for j in jobs]
                        selected_job_title = st.selectbox("Select Job", job_titles, key="top_candidates_job")
                        if st.button("Show Top Candidates", key="show_top_candidates"):
                            job_data = next(j for j in jobs if j['job_title'] == selected_job_title)
                            job_obj = Job(
                                job_id=job_data.get("id"),
                                job_title=job_data.get("job_title"),
                                required_skills=job_data.get("required_skills", [])
                            )
                            ranked_candidates = AnalyzerService.rank_candidates_for_job(job_obj)
                            if ranked_candidates:
                                st.write("**Top Candidates:**")
                                for c, score in ranked_candidates:
                                    st.markdown(f"- **{c.name}** ({c.email}) - Score: **{score}%**")
                            else:
                                st.info("No candidates available yet.")
                    else:
                        st.info("No jobs available.")

                # --- View All Jobs ---
                with tab3:
                    st.subheader("All Jobs")
                    jobs = JobDAO.get_all_jobs()
                    if jobs:
                        for j in jobs:
                            skills_text = ", ".join(j.get("required_skills", []))
                            st.markdown(f"- **{j.get('job_title', 'No Title')}** | Skills: {skills_text}")
                    else:
                        st.info("No jobs added yet.")

            else:
                st.error("❌ Enter both username and password.")

# ----------------- CANDIDATE -----------------
# ----------------- CANDIDATE -----------------
elif role == "Candidate":
    st.subheader("Candidate Registration & Job Compatibility")

    tab1, tab2, tab3 = st.tabs(["Register / Add Skills", "Check Job Compatibility", "View My Profile"])

    # --- Register Candidate ---
    with tab1:
        with st.form("register_candidate_form", clear_on_submit=True):
            name = st.text_input("Name")
            email = st.text_input("Email")
            skills = st.text_input("Skills (comma-separated)")
            submit_candidate = st.form_submit_button("Register")
            if submit_candidate:
                if name and email and skills:
                    candidate = Candidate(
                        name=name.strip(),
                        email=email.strip(),
                        skills=[s.strip() for s in skills.split(",")]
                    )
                    CandidateDAO.add_candidate(candidate)
                    st.success(f"Candidate '{name}' registered successfully!")
                else:
                    st.warning("⚠️ Fill all fields.")

    # --- Check Compatibility ---
    with tab2:
        email = st.text_input("Enter your registered email to check compatibility", key="comp_email")
        jobs = JobDAO.get_all_jobs()
        if jobs:
            job_titles = [j['job_title'] for j in jobs]
            selected_job_title = st.selectbox("Select Job", job_titles, key="comp_job_select")
            if st.button("Check Compatibility", key="check_compat"):
                candidate_data = CandidateDAO.get_candidate_by_email(email.strip())
                if not candidate_data:
                    st.error("Candidate not found")
                else:
                    candidate_obj = Candidate(
                        name=candidate_data.get("name"),
                        email=candidate_data.get("email"),
                        skills=candidate_data.get("skills", [])
                    )
                    job_data = next(j for j in jobs if j['job_title'] == selected_job_title)
                    job_obj = Job(
                        job_id=job_data.get("id"),
                        job_title=job_data.get("job_title"),
                        required_skills=job_data.get("required_skills", [])
                    )
                    score = AnalyzerService.calculate_score(candidate_obj.skills, job_obj.required_skills)
                    st.success(f"Your compatibility score for '{job_obj.job_title}' is {score}%")
        else:
            st.info("No jobs available to check.")

    # --- View My Profile ---
    with tab3:
        view_email = st.text_input("Enter your registered email to view profile", key="view_profile_email")
        if st.button("Show My Profile", key="show_profile_btn"):
            candidate_data = CandidateDAO.get_candidate_by_email(view_email.strip())
            if candidate_data:
                st.markdown(f"**Name:** {candidate_data.get('name')}")
                st.markdown(f"**Email:** {candidate_data.get('email')}")
                st.markdown(f"**Skills:** {', '.join(candidate_data.get('skills', []))}")
            else:
                st.error("Candidate not found")

