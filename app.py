import streamlit as st
import pdfplumber
from langchain_ollama import OllamaLLM

# 1. Setup the AI (Connects to your Docker Llama 3)
llm = OllamaLLM(model="llama3")

def extract_text_from_pdf(file):
    """Helper function to pull text out of the uploaded PDF"""
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

def analyze_resume(resume_text, job_description):
    """The Brain: Asks Llama 3 to compare the two texts"""
    prompt = f"""
    Act as a strict ATS (Applicant Tracking System) Scanner.
    
    JOB DESCRIPTION:
    {job_description}
    
    RESUME TEXT:
    {resume_text}
    
    TASK:
    1. Give a Match Score percentage (0-100%).
    2. List 3-5 specific keywords missing from the resume that are in the Job Description.
    3. Write a tailored "Professional Summary" for this candidate that includes those keywords.
    
    OUTPUT FORMAT:
    **Match Score:** [Percentage]
    **Missing Keywords:** [List]
    **Tailored Summary:** [Text]
    """
    
    return llm.invoke(prompt)

# --- The Website Layout (Streamlit) ---
st.set_page_config(page_title="AI Resume Optimizer", page_icon="🚀")

st.title("🚀 AI Resume ATS Scanner")
st.write("Upload your resume and paste a job description to see if you match!")

# Input Section
col1, col2 = st.columns(2)

with col1:
    uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")

with col2:
    job_desc = st.text_area("Paste Job Description (JD)", height=200)

# The "Analyze" Button
if st.button("Analyze My Resume"):
    if uploaded_file and job_desc:
        with st.spinner("Analyzing... (Llama 3 is reading your file)"):
            try:
                # 1. Extract text from PDF
                resume_text = extract_text_from_pdf(uploaded_file)
                
                # 2. Ask AI
                result = analyze_resume(resume_text, job_desc)
                
                # 3. Show Result
                st.success("Analysis Complete!")
                st.markdown(result)
                
            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.info("Make sure Docker is running! (docker compose up -d)")
    else:
        st.warning("Please upload a resume AND paste a job description.")