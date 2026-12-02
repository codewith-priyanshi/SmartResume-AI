
import streamlit as st

from resume_parser import extract_resume_text
from skills_analyzer import analyze_resume

from career_assistant import (
    generate_interview_questions,
    generate_resume_suggestions
)

from pdf_report import generate_pdf_report

from career_advisor import (
    get_career_recommendations,
    get_learning_roadmap,
    get_skill_recommendations
)


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="SmartResume AI",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------
# DARK DASHBOARD CSS
# --------------------------------

st.markdown("""
<style>

.stApp {
    background: #0B1020;
    color: #F1F5F9;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #11182B;
    border-right: 1px solid #26324A;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

.main .block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

h1, h2, h3 {
    color: #F8FAFC !important;
}

p, label, span {
    color: #CBD5E1;
}

.stTextArea textarea {
    background: #151F35 !important;
    color: white !important;
    border: 1px solid #334155 !important;
    border-radius: 10px !important;
}

[data-testid="stFileUploader"] {
    background: #151F35;
    border: 1px dashed #64748B;
    border-radius: 12px;
    padding: 12px;
}

.stButton > button {
    background: linear-gradient(90deg, #6366F1, #8B5CF6);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.65rem 1.4rem;
    font-weight: 600;
    width: 100%;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #4F46E5, #7C3AED);
    color: white;
    border: none;
}

.stDownloadButton > button {
    background: #2563EB;
    color: white;
    border: none;
    border-radius: 10px;
    width: 100%;
    font-weight: 600;
}

.stDownloadButton > button:hover {
    background: #1D4ED8;
    color: white;
}

[data-testid="stMetric"] {
    background: #151F35;
    border: 1px solid #293750;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricValue"] {
    color: #A78BFA;
}

hr {
    border-color: #26324A;
}

[data-testid="stExpander"] {
    background: #151F35;
    border: 1px solid #293750;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# SESSION STATE
# --------------------------------

if "analysis" not in st.session_state:
    st.session_state["analysis"] = None

if "career_recommendations" not in st.session_state:
    st.session_state["career_recommendations"] = None


# --------------------------------
# SIDEBAR
# --------------------------------

with st.sidebar:

    st.markdown(
        "<h2 style='color:#A78BFA;'>✦ SmartResume AI</h2>",
        unsafe_allow_html=True
    )

    st.caption("INTELLIGENT CAREER ASSISTANT")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Resume Analysis",
            "Interview Prep",
            "Career Assistant",
            "About Project"
        ]
    )

    st.divider()

    st.markdown("### AI Resume Assistant")

    st.caption(
        "Analyze your resume, discover skill gaps "
        "and prepare for interviews."
    )

    st.markdown(
        "<p style='color:#818CF8;'>● System Ready</p>",
        unsafe_allow_html=True
    )


# --------------------------------
# HEADER
# --------------------------------

st.markdown(
    "<h1>Welcome to SmartResume AI ✦</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='font-size:16px;color:#94A3B8;'>"
    "Your intelligent platform for resume analysis, "
    "job matching and interview preparation."
    "</p>",
    unsafe_allow_html=True
)

st.divider()


# --------------------------------
# DASHBOARD PAGE
# --------------------------------

if page == "Dashboard":

    st.subheader("Your Career Dashboard")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Platform", "AI Powered")

    with col2:
        st.metric("Analysis", "Resume Matching")

    with col3:
        st.metric("Preparation", "Interview Ready")

    st.divider()

    st.markdown("### ✨ What SmartResume AI Offers")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("#### 📄 Resume Analysis")

        st.write(
            "Analyze your resume and calculate its "
            "compatibility with a job description."
        )

        st.markdown("#### 🎯 Skills Matching")

        st.write(
            "Identify matched skills and discover "
            "skills missing from your resume."
        )

        st.markdown("#### 🚀 Career Assistant")

        st.write(
            "Discover suitable career options and "
            "get personalized learning roadmaps."
        )

    with col2:

        st.markdown("#### 💡 Resume Improvement")

        st.write(
            "Get suggestions to improve your resume "
            "according to job requirements."
        )

        st.markdown("#### 🎤 Interview Preparation")

        st.write(
            "Generate technical and HR interview "
            "questions based on the job role."
        )

        st.markdown("####  📈 Resume Strength Analysis")

        st.write(
            "Check important resume sections and "
            "identify areas that need improvement."
        )

    st.divider()

    st.info(
        "Go to Resume Analysis from the sidebar "
        "to start analyzing your resume."
    )


# --------------------------------
# RESUME ANALYSIS PAGE
# --------------------------------

elif page == "Resume Analysis":

    st.subheader("📄 Resume Analysis")

    st.write(
        "Upload your resume and enter the job description "
        "to calculate your job compatibility."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### Upload Resume")

        uploaded_file = st.file_uploader(
            "Choose PDF or image file",
            type=["pdf", "jpg", "jpeg", "png"]
        )

    with col2:

        st.markdown("### Job Description")

        job_description = st.text_area(
            "Paste the job description",
            height=180,
            placeholder="Enter job title, skills and requirements..."
        )

    st.write("")

    # ANALYZE AND CLEAR BUTTONS

    col_analyze, col_clear = st.columns(2)

    with col_analyze:

        analyze_button = st.button(
            "✦ Analyze My Resume",
            type="primary",
            use_container_width=True
        )

    with col_clear:

        clear_button = st.button(
            "🗑️ Clear Analysis",
            use_container_width=True
        )

    # CLEAR PREVIOUS ANALYSIS

    if clear_button:

        st.session_state["analysis"] = None

        st.session_state["career_recommendations"] = None

        st.rerun()

    # ANALYZE RESUME

    if analyze_button:

        if uploaded_file is None:

            st.warning("Please upload your resume.")

        elif not job_description.strip():

            st.warning("Please enter a job description.")

        else:

            try:

                with st.spinner("Analyzing your resume..."):

                    resume_text = extract_resume_text(uploaded_file)

                    if not resume_text.strip():

                        st.warning(
                            "No text found. Please check your resume."
                        )

                    else:

                        result = analyze_resume(
                            resume_text,
                            job_description
                        )

                        interview_result = generate_interview_questions(
                            job_description
                        )

                        improvement_result = generate_resume_suggestions(
                            resume_text,
                            job_description
                        )

                        st.session_state["analysis"] = {
                            "result": result,
                            "interview": interview_result,
                            "improvement": improvement_result,
                            "resume_text": resume_text
                        }

                        st.session_state["career_recommendations"] = None

                        st.success("Resume analysis completed!")

            except Exception as e:

                st.error(f"Something went wrong: {e}")


    # DISPLAY ANALYSIS RESULTS

    if st.session_state["analysis"] is not None:

        data = st.session_state["analysis"]

        result = data["result"]

        interview_result = data["interview"]

        improvement_result = data["improvement"]

        resume_text = data["resume_text"]

        st.divider()

        st.markdown("## 📊 Resume Analysis Results")

        score = result["score"]

        if score >= 75:

            st.success("Excellent! Your resume is a good match.")

        elif score >= 50:

            st.warning("Moderate match. Some improvements are needed.")

        else:

            st.error("Low match. Your resume needs improvement.")

        # SCORE CARDS

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                "Resume Effectiveness",
                f"{score}%"
            )

        with col2:

            st.metric(
                "Text Similarity",
                f'{result["similarity"]}%'
            )

        with col3:

            st.metric(
                "Skill Match",
                f'{result["skill_score"]}%'
            )

        st.progress(max(0, min(100, score)) / 100)

        st.divider()

        # MATCHED AND MISSING SKILLS

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### 🟢 Matched Skills")

            if result["matched_skills"]:

                for skill in result["matched_skills"]:

                    st.success(skill)

            else:

                st.write("No matching skills detected.")

        with col2:

            st.markdown("### 🔴 Missing Skills")

            if result["missing_skills"]:

                for skill in result["missing_skills"]:

                    st.error(skill)

            else:

                st.success("No missing skills detected.")

        st.divider()

        # RESUME IMPROVEMENT

        st.markdown("## 💡 Resume Improvement Suggestions")

        for suggestion in result["suggestions"]:

            st.info(suggestion)

        for suggestion in improvement_result["suggestions"]:

            st.info(suggestion)


        # --------------------------------
        # RESUME STRENGTH ANALYSIS
        # --------------------------------

        st.divider()

        st.markdown("## 📈 Resume Strength Analysis")

        resume_lower = resume_text.lower()

        sections = {
            "Contact Information": [
                "email", "phone", "contact"
            ],
            "Education": [
                "education", "degree", "university", "college"
            ],
            "Technical Skills": [
                "skills", "technical skills", "programming"
            ],
            "Projects": [
                "projects", "project"
            ],
            "Experience / Internship": [
                "experience", "internship", "intern"
            ],
            "Certifications": [
             "certification","certifications","certificate","certificates","courses","training"
             ]
        }

        section_results = {}

        for section, keywords in sections.items():

            found = any(
                keyword in resume_lower
                for keyword in keywords
            )

            section_results[section] = found

        total_sections = len(section_results)

        completed_sections = sum(section_results.values())

        strength_score = round(
            (completed_sections / total_sections) * 100
        )

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Resume Strength Score",
                f"{strength_score}%"
            )

        with col2:

            st.metric(
                "Sections Detected",
                f"{completed_sections}/{total_sections}"
            )

        st.progress(strength_score / 100)

        st.markdown("### 📋 Section-wise Analysis")

        for section, found in section_results.items():

            if found:

                st.success(f"✓ {section} detected")

            else:

                st.warning(
                    f"⚠️ {section} missing or not detected"
                )

        st.markdown("### 💡 Recommendations")

        if strength_score == 100:

            st.success(
                "Your resume contains all the important sections. "
                "Keep improving the quality of your content."
            )

        else:

            missing_sections = [
                section
                for section, found in section_results.items()
                if not found
            ]

            for section in missing_sections:

                st.info(
                    f"Consider adding or improving your {section} section."
                )

        st.caption(
            "Note: This score checks the presence of resume sections. "
            "It does not measure the actual quality of their content."
        )

        st.divider()

        # INTERVIEW QUESTIONS

        st.markdown("## 🎤 Interview Questions Generator")

        st.markdown("### 💻 Technical Interview Questions")

        if interview_result["technical"]:

            for i, question in enumerate(
                interview_result["technical"], 1
            ):

                st.write(f"**Q{i}.** {question}")

        else:

            st.info("No technical questions detected.")

        st.markdown("### 👩‍💼 HR Interview Questions")

        for i, question in enumerate(
            interview_result["hr"], 1
        ):

            st.write(f"**Q{i}.** {question}")

        st.divider()

        # PDF DOWNLOAD

        st.markdown("## 📥 Download Analysis Report")

        try:

            pdf_file = generate_pdf_report(
    result,
    improvement_result,
    interview_result,
    {
        "score": strength_score,
        "completed_sections": completed_sections,
        "total_sections": total_sections,
        "sections": section_results
    }
)

            st.download_button(
                label="Download Resume Analysis Report (PDF)",
                data=pdf_file,
                file_name="SmartResume_AI_Report.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        except Exception as e:

            st.error(f"PDF generation error: {e}")

        # RESUME DETAILS

        with st.expander("View Detected Resume Skills"):

            st.write(result["resume_skills"])

        with st.expander("View Extracted Resume Text"):

            st.text_area(
                "Resume Content",
                resume_text,
                height=250
            )


# --------------------------------
# INTERVIEW PREP PAGE
# --------------------------------

elif page == "Interview Prep":

    st.subheader("🎤 Interview Preparation")

    st.write(
        "Generate interview questions according to your "
        "target job description."
    )

    prep_jd = st.text_area(
        "Enter Job Description",
        height=200,
        placeholder="Paste your job description here..."
    )

    if st.button("Generate Interview Questions"):

        if not prep_jd.strip():

            st.warning("Please enter a job description.")

        else:

            interview = generate_interview_questions(prep_jd)

            st.markdown("### 💻 Technical Questions")

            if interview["technical"]:

                for i, question in enumerate(
                    interview["technical"], 1
                ):

                    st.write(f"**Q{i}.** {question}")

            else:

                st.info("No technical questions available.")

            st.markdown("### 👩‍💼 HR Questions")

            for i, question in enumerate(
                interview["hr"], 1
            ):

                st.write(f"**Q{i}.** {question}")


# --------------------------------
# CAREER ASSISTANT PAGE
# --------------------------------

elif page == "Career Assistant":

    st.subheader("🚀 AI Career Assistant")

    st.write(
        "Discover suitable career options based on your "
        "resume skills and explore your learning roadmap."
    )

    st.divider()

    if st.session_state["analysis"] is None:

        st.warning(
            "Please analyze your resume first. "
            "Go to Resume Analysis, upload your resume "
            "and click Analyze My Resume."
        )

    else:

        resume_result = st.session_state["analysis"]["result"]

        resume_skills = resume_result["resume_skills"]

        st.markdown("### 🧠 Your Detected Skills")

        if resume_skills:

            st.write(", ".join(resume_skills))

        else:

            st.warning("No skills were detected in your resume.")

        st.divider()

        if st.button(
            "✦ Generate My Career Recommendations",
            type="primary"
        ):

            with st.spinner("Finding suitable career paths..."):

                recommendations = get_career_recommendations(
                    resume_skills
                )

                st.session_state["career_recommendations"] = (
                    recommendations
                )

        recommendations = st.session_state["career_recommendations"]

        if recommendations:

            st.markdown("## 🎯 Recommended Career Roles")

            st.caption(
                "Career match scores are estimated from the "
                "skills detected in your resume."
            )

            top_role = recommendations[0]

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Best Matching Role",
                    top_role["role"]
                )

            with col2:

                st.metric(
                    "Career Match",
                    f'{top_role["score"]}%'
                )

            with col3:

                st.metric(
                    "Skills Found",
                    len(top_role["matched_skills"])
                )

            st.divider()

            # ALL CAREER ROLES

            st.markdown("### 📊 Career Role Matching")

            for item in recommendations:

                with st.expander(
                    f'{item["role"]} — {item["score"]}% Match'
                ):

                    st.progress(
                        max(0, min(100, item["score"])) / 100
                    )

                    col1, col2 = st.columns(2)

                    with col1:

                        st.markdown("**Matched Skills**")

                        if item["matched_skills"]:

                            for skill in item["matched_skills"]:

                                st.success(skill)

                        else:

                            st.write("No matched skills.")

                    with col2:

                        st.markdown("**Skills to Learn**")

                        if item["missing_skills"]:

                            for skill in item["missing_skills"]:

                                st.warning(skill)

                        else:

                            st.success("All listed skills matched!")

            st.divider()

            # SKILL RECOMMENDATIONS

            st.markdown("## 📚 Recommended Skills to Learn")

            skill_result = get_skill_recommendations(
                recommendations
            )

            if skill_result:

                st.write(
                    f'Based on your highest matching role: '
                    f'**{skill_result["role"]}**'
                )

                if skill_result["missing_skills"]:

                    for skill in skill_result["missing_skills"]:

                        st.info(f"Learn {skill}")

                else:

                    st.success(
                        "You have matched all the listed skills "
                        "for this role!"
                    )

            st.divider()

            # CAREER ROADMAP

            st.markdown("## 🗺️ Your Career Learning Roadmap")

            available_roles = [
                item["role"] for item in recommendations
            ]

            selected_role = st.selectbox(
                "Choose your target career role",
                available_roles
            )

            if st.button("Generate Learning Roadmap"):

                roadmap = get_learning_roadmap(selected_role)

                st.markdown(
                    f"### Learning Path for {selected_role}"
                )

                if roadmap:

                    for i, step in enumerate(roadmap, 1):

                        st.markdown(
                            f"**Step {i}.** {step}"
                        )

                    st.success(
                        "Complete these learning steps "
                        "to strengthen your career profile."
                    )

                else:

                    st.info("No roadmap available for this role.")

            st.divider()

            st.caption(
                "Note: Career recommendations are based on "
                "predefined role-skill matching rules. "
                "They are guidance, not a guarantee of employment."
            )


# --------------------------------
# ABOUT PROJECT PAGE
# --------------------------------

elif page == "About Project":

    st.subheader("About SmartResume AI")

    st.write(
        "SmartResume AI is an intelligent resume analysis "
        "and job matching system developed using Python "
        "and Streamlit."
    )

    st.markdown("### Technologies Used")

    technologies = [
        "Python",
        "Streamlit",
        "Machine Learning",
        "TF-IDF",
        "Cosine Similarity",
        "Scikit-learn",
        "PyPDF2",
        "Tesseract OCR",
        "ReportLab"
    ]

    for technology in technologies:

        st.write(f"• {technology}")

    st.divider()

    st.markdown("### Project Features")

    features = [
        "Resume Analysis",
        "Job Description Matching",
        "Skills Gap Analysis",
        "Resume Improvement Suggestions",
        "Resume Strength Analysis",
        "Technical and HR Interview Questions",
        "AI Career Assistant",
        "Career Role Recommendations",
        "Personalized Learning Roadmap",
        "PDF Analysis Report"
    ]

    for feature in features:

        st.write(f"✓ {feature}")

    st.divider()

    st.caption(
        "SmartResume AI | Intelligent Resume Analysis and Career Assistant"
    )
