import streamlit as st
from skill_gap_analyzer import analyze_skill_gaps
from resume_parser import extract_resume_text
from skills_analyzer import analyze_resume
from resume_rewriter import rewrite_resume_bullet
from summary_generator import generate_resume_summary
from career_assistant import (
    generate_interview_questions,
    generate_resume_suggestions
)

from pdf_report import generate_pdf_report
from llm_engine import generate_resume_analysis

from career_advisor import (
    get_career_recommendations,
    get_learning_roadmap,
    get_skill_recommendations
)

from hybrid_matcher import calculate_hybrid_score


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="SmartResume AI",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# DARK DASHBOARD CSS
# ==========================================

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
}

.stDownloadButton > button {
    background: #2563EB;
    color: white;
    border: none;
    border-radius: 10px;
    width: 100%;
    font-weight: 600;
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


# ==========================================
# SESSION STATE
# ==========================================

if "analysis" not in st.session_state:
    st.session_state["analysis"] = None

if "career_recommendations" not in st.session_state:
    st.session_state["career_recommendations"] = None


# ==========================================
# SIDEBAR
# ==========================================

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
            "About Project",
            "Resume Rewriter",
            "AI Summary Generator"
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


# ==========================================
# HEADER
# ==========================================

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


# ==========================================
# DASHBOARD PAGE
# ==========================================

if page == "Dashboard":

    st.subheader("Your Career Dashboard")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Platform", "AI Powered")

    with col2:
        st.metric("Analysis", "Hybrid AI Matching")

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

        st.markdown("#### 📈 Resume Strength Analysis")
        st.write(
            "Check important resume sections and "
            "identify areas that need improvement."
        )

        st.markdown("#### 🧠 Local LLM Intelligence")
        st.write(
            "Get detailed resume analysis using "
            "the Qwen language model."
        )

    st.divider()

    st.info(
        "Go to Resume Analysis from the sidebar "
        "to start analyzing your resume."
    )


# ==========================================
# RESUME ANALYSIS PAGE
# ==========================================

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

    # CLEAR ANALYSIS

    if clear_button:

        st.session_state["analysis"] = None
        st.session_state["career_recommendations"] = None

        st.rerun()

    # ======================================
    # ANALYZE RESUME
    # ======================================

    if analyze_button:

        if uploaded_file is None:

            st.warning("Please upload your resume.")

        elif not job_description.strip():

            st.warning("Please enter a job description.")

        else:

            try:

                with st.spinner("Extracting resume text..."):

                    resume_text = extract_resume_text(uploaded_file)

                if not resume_text or not resume_text.strip():

                    st.warning(
                        "No text found. Please check your resume."
                    )

                else:

                    with st.spinner("Running traditional analysis..."):

                        result = analyze_resume(
                            resume_text,
                            job_description
                        )

                    # HYBRID MATCHING ENGINE

                    with st.spinner(
                        "Running Hybrid AI Matching Engine..."
                    ):

                        hybrid_result = calculate_hybrid_score(
                            resume_text,
                            job_description,
                            result
                        )

                    # INTERVIEW QUESTIONS

                    interview_result = generate_interview_questions(
                        job_description
                    )

                    # RESUME SUGGESTIONS

                    improvement_result = generate_resume_suggestions(
                        resume_text,
                        job_description
                    )

                     # LOCAL LLM ANALYSIS

                    with st.spinner(
                        "Qwen AI is analyzing your resume..."
                    ):

                        llm_result = generate_resume_analysis(
                            resume_text,
                            job_description,
                            hybrid_result
                        )

                    # PERSONALIZED SKILL GAP ANALYSIS

                    skill_gap_result = analyze_skill_gaps(
                        result["resume_skills"],
                        result["missing_skills"]
                    )

                    # SAVE RESULTS

                    st.session_state["analysis"] = {

                        "result": result,

                        "hybrid": hybrid_result,

                        "interview": interview_result,

                        "improvement": improvement_result,

                        "llm_analysis": llm_result,

                        "skill_gap": skill_gap_result,

                        "resume_text": resume_text

                    }

                    st.session_state["career_recommendations"] = None

                    st.success(
                        "Resume analysis completed successfully!"
                    )

            except Exception as e:

                st.error(f"Something went wrong: {e}")


    # ======================================
    # DISPLAY RESULTS
    # ======================================

    if st.session_state["analysis"] is not None:

        data = st.session_state["analysis"]

        result = data["result"]

        hybrid = data["hybrid"]

        interview_result = data["interview"]

        improvement_result = data["improvement"]

        llm_result = data.get("llm_analysis", {})

        resume_text = data["resume_text"]

        score = hybrid["hybrid_score"]

        st.divider()

        st.markdown("## 📊 Resume Analysis Results")


        # ==================================
        # HYBRID AI MATCHING ENGINE
        # ==================================

        st.markdown("## 🧠 Hybrid AI Matching Analysis")

        st.caption(
            "Combined analysis using TF-IDF, "
            "Sentence Transformers and Skill Matching."
        )

        if score >= 75:

            st.success(
                "Excellent! Your resume shows a strong match."
            )

        elif score >= 50:

            st.warning(
                "Moderate match. Some improvements are needed."
            )

        else:

            st.error(
                "Your resume needs further improvement."
            )

        # SCORE CARDS

        col1, col2, col3, col4 = st.columns(4)

        with col1:

            st.metric(
                "Final Hybrid Score",
                f'{hybrid["hybrid_score"]}%'
            )

        with col2:

            st.metric(
                "TF-IDF Score",
                f'{hybrid["tfidf_score"]}%'
            )

        with col3:

            st.metric(
                "Semantic Score",
                f'{hybrid["semantic_score"]}%'
            )

        with col4:

            st.metric(
                "Skill Match",
                f'{hybrid["skill_score"]}%'
            )

        st.progress(
            max(0, min(100, score)) / 100
        )

        # SCORE BREAKDOWN GRAPH

        st.markdown("### 📈 Matching Score Breakdown")

        chart_data = {
            "Matching Technique": [
                "TF-IDF",
                "Semantic Matching",
                "Skill Matching"
            ],

            "Score": [
                hybrid["tfidf_score"],
                hybrid["semantic_score"],
                hybrid["skill_score"]
            ]
        }

        st.bar_chart(
    {
        "Score": {
            "TF-IDF": hybrid["tfidf_score"],
            "Semantic": hybrid["semantic_score"],
            "Skill Matching": hybrid["skill_score"]
        }
    }
)

        st.caption(
            "Hybrid score = 30% TF-IDF + 40% Semantic + 30% Skills. "
            "This is an indicative matching score, not a hiring probability."
        )

        st.divider()


        # ==================================
        # MATCHED AND MISSING SKILLS
        # ==================================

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


        # ==================================
        # RESUME IMPROVEMENT
        # ==================================

        st.markdown("## 💡 Resume Improvement Suggestions")

        for suggestion in result["suggestions"]:
            st.info(suggestion)

        for suggestion in improvement_result["suggestions"]:
            st.info(suggestion)


        # ==================================
        # LOCAL LLM RESUME INTELLIGENCE
        # ==================================

        st.divider()

        st.markdown("## 🧠 Qwen AI Resume Intelligence")

        st.caption(
            "Analysis generated locally using Qwen 2.5:3B "
            "through Ollama."
        )

        if isinstance(llm_result, dict) and "error" in llm_result:

            st.warning(llm_result["error"])

            st.caption(
                "Traditional resume analysis is still available. "
                "Check that Ollama is running and analyze again."
            )

        elif isinstance(llm_result, dict) and llm_result:

            st.markdown("### 📝 AI Resume Summary")

            st.write(
                llm_result.get(
                    "resume_summary",
                    "Not provided."
                )
            )

            st.markdown("### 🎯 Job Match Analysis")

            st.write(
                llm_result.get(
                    "job_match_analysis",
                    "Not provided."
                )
            )

            col1, col2 = st.columns(2)

            with col1:

                st.markdown("### 💪 AI-Identified Strengths")

                strengths = llm_result.get("strengths", [])

                if strengths:

                    for item in strengths:
                        st.success(str(item))

                else:

                    st.info("No strengths returned.")

            with col2:

                st.markdown("### 🔍 AI-Identified Weaknesses")

                weaknesses = llm_result.get("weaknesses", [])

                if weaknesses:

                    for item in weaknesses:
                        st.warning(str(item))

                else:

                    st.info("No weaknesses returned.")

            st.markdown("### 📌 AI-Identified Missing Skills")

            missing_ai_skills = llm_result.get(
                "missing_skills",
                []
            )

            if missing_ai_skills:

                for item in missing_ai_skills:
                    st.error(str(item))

            else:

                st.success(
                    "No missing skills reported by the model."
                )

            st.markdown(
                "### 🚀 Personalized AI Improvement Suggestions"
            )

            ai_suggestions = llm_result.get(
                "improvement_suggestions",
                []
            )

            if ai_suggestions:

                for item in ai_suggestions:
                    st.info(str(item))

            else:

                st.info("No additional suggestions returned.")

            st.markdown("### 🎤 AI-Generated Interview Questions")

            ai_questions = llm_result.get(
                "interview_questions",
                []
            )

            if ai_questions:

                for i, question in enumerate(ai_questions, 1):
                    st.write(f"**Q{i}.** {question}")

            else:

                st.info("No interview questions returned.")

        else:

            st.info(
                "Run resume analysis to generate the local LLM report."
            )

        
        # ==================================
        # PERSONALIZED SKILL GAP ANALYSIS
        # ==================================

        st.divider()

        st.markdown("## 🎯 Personalized Skill Gap Analysis")

        skill_gap = data.get("skill_gap", {})

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "High Priority",
                len(skill_gap.get("high_priority", []))
            )

        with col2:
            st.metric(
                "Medium Priority",
                len(skill_gap.get("medium_priority", []))
            )

        with col3:
            st.metric(
                "Low Priority",
                len(skill_gap.get("low_priority", []))
            )

        st.markdown("### 🔴 High Priority Skills")

        for skill in skill_gap.get("high_priority", []):
            st.error(f"⚠️ {skill}")

        st.markdown("### 🟡 Medium Priority Skills")

        for skill in skill_gap.get("medium_priority", []):
            st.warning(f"📌 {skill}")

        st.markdown("### 🟢 Low Priority Skills")

        for skill in skill_gap.get("low_priority", []):
            st.info(f"📚 {skill}")

        st.markdown("### 💡 Personalized Learning Recommendations")

        for item in skill_gap.get("recommendations", []):

            with st.expander(
                f'{item["skill"]} — {item["priority"]} Priority'
            ):

                st.write(item["recommendation"])


        # ==================================
        # RESUME STRENGTH ANALYSIS
        # ==================================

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
                "certification",
                "certifications",
                "certificate",
                "certificates",
                "courses",
                "training"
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


        # ==================================
        # INTERVIEW QUESTIONS
        # ==================================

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


        # ==================================
        # PDF DOWNLOAD WITH HYBRID SCORE
        # ==================================

        st.markdown("## 📥 Download Analysis Report")

        try:

            report_result = result.copy()

            report_result["score"] = hybrid["hybrid_score"]

            pdf_file = generate_pdf_report(
                report_result,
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


        # ==================================
        # RESUME DETAILS
        # ==================================

        with st.expander("View Detected Resume Skills"):

            st.write(result["resume_skills"])

        with st.expander("View Extracted Resume Text"):

            st.text_area(
                "Resume Content",
                resume_text,
                height=250
            )


# ==========================================
# INTERVIEW PREP PAGE
# ==========================================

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


# ==========================================
# CAREER ASSISTANT PAGE
# ==========================================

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


# ==========================================
# ABOUT PROJECT PAGE
# ==========================================
elif page == "Resume Rewriter":

    st.subheader("✍️ AI-Powered Resume Rewriter")

    st.write(
        "Enter an existing resume bullet point and optionally a job description. "
        "Qwen AI will rewrite it professionally without inventing achievements."
    )

    original_text = st.text_area(
        "Original Resume Bullet Point",
        height=130,
        placeholder="Example: Worked on a Python project..."
    )

    rewrite_jd = st.text_area(
        "Target Job Description (Optional)",
        height=180,
        placeholder="Paste the job description here..."
    )

    if st.button(
        "✦ Rewrite Resume Bullet",
        type="primary",
        use_container_width=True
    ):

        if not original_text.strip():

            st.warning("Please enter a resume sentence.")

        else:

            with st.spinner("Qwen AI is improving your resume bullet..."):

                rewrite_result = rewrite_resume_bullet(
                    original_text,
                    rewrite_jd
                )

            if "error" in rewrite_result:

                st.error(rewrite_result["error"])

            else:

                st.markdown("### Original Statement")

                st.write(
                    rewrite_result.get("original_text", original_text)
                )

                st.markdown("### ✨ Improved Resume Bullet")

                improved_text = rewrite_result.get(
                    "improved_text",
                    "No improved text returned."
                )

                st.success(improved_text)

                st.code(improved_text)

                st.markdown("### 💡 What Was Improved")

                st.write(
                    rewrite_result.get(
                        "explanation",
                        "No explanation returned."
                    )
                )

elif page == "AI Summary Generator":

    st.subheader("✨ AI-Powered Resume Summary Generator")

    st.write(
        "Generate a professional, ATS-friendly resume summary "
        "using your resume and target job description."
    )

    if st.session_state.get("analysis"):

        resume_text = st.session_state["analysis"].get(
            "resume_text", ""
        )

    else:
        resume_text = ""
    if resume_text:
        st.success("Previously analyzed resume detected!")
        summary_jd = st.text_area(
            "Target Job Description",
            height=180,
            placeholder="Paste the job description here..."
        )
        if st.button("Generate Summary From My Resume", type="primary"):

            with st.spinner("Qwen AI is generating your professional summary..."):

                summary_result = generate_resume_summary(
                  resume_text,
                  summary_jd
            )

            if "error" in summary_result:
                st.error(summary_result["error"])

            else:
                st.markdown("### ✨ Professional Summary")

                st.success(
                    summary_result.get("professional_summary", "")
                )

                st.markdown("### 💪 Key Strengths")

                for strength in summary_result.get("key_strengths", []):
                    st.write(f"• {strength}")

                st.markdown("### 🎯 Suggested Resume Headline")

                headline = summary_result.get("suggested_headline", "")
                st.info(headline)
                st.code(headline)

    else:
        st.info(
            "Please analyze your resume first from the Resume Analysis page. "
            "Your analyzed resume will be used here."
        )

                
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
        "Local LLM (Qwen 2.5:3B via Ollama)",
        "Natural Language Processing (NLP)",
        "Sentence Transformers",
        "all-MiniLM-L6-v2",
        "Hybrid AI Matching Engine",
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
        "Local LLM-Powered Resume Intelligence",
        "AI-Generated Resume Summary and Feedback",
        "Hybrid AI Job Description Matching",
        "Semantic Resume Matching",
        "TF-IDF Text Similarity",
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
