import streamlit as st
from PyPDF2 import PdfReader
import google.generativeai as genai
from dotenv import load_dotenv
import os
import re

load_dotenv()#open .env file

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")

st.title("AI Resume Assistant")
st.caption("Analyze, improve, and optimize your resume using AI")

file_input =st.file_uploader("Upload your resume", type=["pdf"])
col1, col2 = st.columns(2)
with col1:
        analyze = st.button(
        " ATS Analysis",
        use_container_width=True,disabled=(file_input is None)
    )

with col2:
        rewrite = st.button(
        "Rewrite Resume",
        use_container_width=True,disabled=(file_input is None)
    )      
st.divider()
col3, col4 = st.columns(2)

with col3:
        role = st.button(
        " Role Recommendations",
        use_container_width=True,disabled=(file_input is None)
    )

with col4:
        job = st.button(
        " JD Matching",
        use_container_width=True,disabled=(file_input is None)
    )

if file_input :
    
    reader = PdfReader(file_input) #resume.pdf->pdf reader->reader
    resume_text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        
        if page_text:
            resume_text += page_text

    if not resume_text.strip():
        st.error(
        "Could not extract text from this PDF. Try another file."
        )
        
        st.stop()
    job_description = st.text_area(
"Paste the Job Description here(Only required for JD Matching)")
        
        
    
   
    if analyze:
        
        prompt = f"""
You are an ATS (Applicant Tracking System) evaluator.

Evaluate the resume using this rubric:

1. Keyword Match (25 points)
2. Format & Parseability (20 points)
3. Work Experience Relevance (20 points)
4. Education Match (10 points)
5. Resume Structure & Completeness (15 points)
6. Skills Section Quality (10 points)

For each category:
- Provide the score obtained.
- Explain why the score was given.
- Suggest improvements.

Then provide:
- Total ATS Score out of 100.
- ATS Rating:
    85-100 = ATS Ready
    70-84 = Good, minor fixes needed
    50-69 = Needs work
    Below 50 = High risk of rejection.

Resume:
{resume_text}
"""
        with st.spinner("Analyzing your resume..."):
            response = model.generate_content(prompt, generation_config={"temperature": 0,})
        score_match = re.search(
            r"Total ATS Score.*?(\d+)/100",
            response.text,
            re.IGNORECASE
        )
        if score_match:
            score = int(score_match.group(1))

            if score >= 85:
                st.success(f"ATS Ready ({score}/100)")

            elif score >= 70:
                st.info(f" Good, minor fixes needed ({score}/100)")

            elif score >= 50:
                st.warning(f" Needs Work ({score}/100)")

            else:
                st.error(f" High risk of rejection ({score}/100)")
        else:
            st.warning("Could not extract ATS score automatically.")        
        st.write(response.text)
        
    if rewrite:
            rewrite_prompt = f"""
            You are an expert resume writer.
            Rewrite the following resume to make it:

            - More ATS-friendly
            - More professional
            - More impactful
            - Use strong action verbs
            - Improve clarity and readability
            - Quantify achievements where possible
            - Preserve factual accuracy (do not invent experiences)

            Provide the improved version in a clean resume format.

            Resume:
            {resume_text}
            """
            with st.spinner("Rewriting your resume..."):
                rewrite_response = model.generate_content(rewrite_prompt)
            st.subheader("Here is your Improved Resume")
            st.markdown(rewrite_response.text)
            st.download_button(
            label=" Download Improved Resume",
            data=rewrite_response.text,
            file_name="improved_resume.txt",
            mime="text/plain"
            )
            
    if job:
        
         
        if not job_description.strip():
            st.warning("Please paste a job description first.")
        else:
            jd_prompt = f"""
        You are a career assistant.

        Compare the following resume with the job description.

        Provide:

        1. Match score out of 100.
        2. Skills that align well.
        3. Missing skills.
        4. Suggestions to improve the resume for this role.

        Resume:
        {resume_text}

        Job Description:
        {job_description}
        """
            with st.spinner("Matching your resume with the job description..."):
                jd_response = model.generate_content(jd_prompt,generation_config={"temperature": 0})

            
            st.write(jd_response.text)
        
    
    if role:
        role_prompt = f"""
        You are a career advisor.

        Analyze the following resume and recommend the top 5 job roles that best match the candidate's profile.

        For each role provide:

        1. Job Title
        2. Why the candidate is suitable for this role
        3. Skills that make them a strong fit
        4. Skills they should improve to become more competitive

        Resume:
        {resume_text}
        """
        with st.spinner("Finding suitable career paths..."):

            role_response = model.generate_content(role_prompt, generation_config={"temperature": 0})

        st.subheader(" Recommended Career Paths")

        st.write(role_response.text)
st.divider()



st.markdown(
    """
    <div style='text-align: center; color: pink; font-size: 14px;'>
        Developed by Tushita Gupta
    </div>
    """,
    unsafe_allow_html=True
)
st.divider()
    



