
# SmartResume AI

### AI-Powered Resume Analysis and Career Assistance Platform

SmartResume AI is an intelligent resume analysis platform designed to help job seekers evaluate their resumes against specific job descriptions, identify skill gaps, and improve their career preparation.

The platform combines Natural Language Processing, Machine Learning techniques, and Large Language Models to provide meaningful resume insights and personalized career recommendations.

## Features

- **Resume Parsing:** Extract text from uploaded resumes.
- **Resume Analysis:** Analyze resume content and identify relevant skills.
- **Job Description Matching:** Evaluate how well a resume matches a given job description.
- **Hybrid Matching:** Combine TF-IDF, semantic similarity, and skill matching.
- **AI-Powered Analysis:** Generate resume insights using a locally running LLM.
- **Skill Gap Analysis:** Identify missing skills and categorize improvement priorities.
- **Resume Improvement:** Generate suggestions for improving resume bullet points.
- **Career Recommendations:** Get career suggestions based on resume skills.
- **Learning Roadmap:** Explore recommended learning paths.
- **Interview Preparation:** Generate role-related interview questions.
- **Resume Summary:** Generate professional resume summaries.
- **PDF Report:** Download resume analysis reports.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Machine Learning | Scikit-learn |
| NLP | TF-IDF, Cosine Similarity |
| Semantic Matching | Sentence Transformers |
| LLM | Ollama, Qwen 2.5:3B |
| PDF Processing | PDF extraction libraries |
| OCR | Tesseract |
| Version Control | Git and GitHub |

## Project Structure

```text
SmartResumeAI/
│
├── app.py
├── resume_parser.py
├── skills_analyzer.py
├── hybrid_matcher.py
├── semantic_matcher.py
├── llm_engine.py
├── skill_gap_analyzer.py
├── resume_rewriter.py
├── summary_generator.py
├── career_advisor.py
├── career_assistant.py
├── pdf_report.py
│
├── test_hybrid.py
├── test_llm.py
├── test_resume_analysis.py
├── test_semantic.py
│
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/codewith-priyanshi/SmartResume-AI.git
```

### 2. Open the Project Folder

```bash
cd SmartResume-AI
```

### 3. Install Dependencies

Install the required Python packages according to your project dependencies.

### 4. Set Up Ollama

Install Ollama and download the Qwen model:

```bash
ollama pull qwen2.5:3b
```

Make sure Ollama is running before using AI-powered features.

### 5. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## How It Works

1. Upload your resume.
2. Enter the target job description.
3. Analyze your resume.
4. Review the matching score and skill gaps.
5. Explore AI-generated suggestions and career recommendations.
6. Download your analysis report.

## Project Objective

The main objective of SmartResume AI is to simplify the resume evaluation process and help job seekers understand how effectively their resumes align with job requirements.

## Future Enhancements

- Integration with more AI language models.
- Advanced resume optimization.
- Support for additional resume formats.
- Personalized career guidance.
- Improved job recommendation capabilities.

## Author

**Priyanshi Sharma**

MCA – Artificial Intelligence and Machine Learning

GitHub: [codewith-priyanshi](https://github.com/codewith-priyanshi)

---

*SmartResume AI – Making Resume Analysis Smarter.*
