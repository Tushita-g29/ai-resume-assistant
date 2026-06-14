# AI Resume Assistant

An AI-powered resume optimization platform that helps users improve their resumes through ATS analysis, resume rewriting, job description matching, and personalized role recommendations.

## Live Demo

🔗 https://ai-resume-assistantxtushita.streamlit.app/

---

## Features

### ATS Resume Analysis

* Evaluates resumes using a weighted ATS scoring framework.
* Provides detailed feedback across multiple categories:

  * Keyword Match
  * Format & Parseability
  * Work Experience Relevance
  * Education Match
  * Resume Structure & Completeness
  * Skills Section Quality
* Displays color-coded ATS ratings.

### Resume Rewriting

* Rewrites resumes to improve professionalism and ATS compatibility.
* Enhances clarity and impact using strong action verbs.
* Preserves factual accuracy.
* Allows users to download the improved resume.

### Job Description Matching

* Compares resumes against a specific job description.
* Generates a match score.
* Identifies aligned skills and missing skills.
* Suggests improvements to increase compatibility.

### Role Recommendations

* Recommends suitable career paths based on resume content.
* Highlights strengths relevant to each role.
* Identifies skill gaps for career growth.

---

## Tech Stack

* Python
* Streamlit
* Google Gemini API
* PyPDF2
* python-dotenv
* Regular Expressions (Regex)

---


## Installation

1. Clone the repository:

```bash
git clone https://github.com/Tushita-g29/ai-resume-assistant.git
```

2. Navigate to the project directory:

```bash
cd ai-resume-assistant
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

5. Run the application:

```bash
streamlit run app.py
```

---

## Future Improvements

* Structured JSON outputs for more reliable score extraction.
* Before vs After resume comparison interface.
* Enhanced analytics and resume insights.
* Support for additional resume formats.

---

## Author

Developed by **Tushita Gupta**

GitHub: https://github.com/Tushita-g29
