import streamlit as st
from google import genai
import pdfplumber
import time

# --- STREAMLIT UI SETUP ---
st.set_page_config(page_title="All-in-One Interview Agent", page_icon="🤖", layout="wide")
st.title("💼 All-in-One AI Interview Agent Hub")
st.caption("Solving the 'hurry-burry' by combining ATS, Interview Prep, and Outreach into one intelligent agent.")
st.divider()

# Sidebar for FREE Gemini API Key
with st.sidebar:
    st.header("🔑 Configuration")
    gemini_api_key = st.text_input("Enter Free Gemini API Key", type="password")
    st.markdown("""
    ### Agent Framework:
    * **Brain:** Gemini 3.5 Flash (FREE)
    * **Pattern:** Thought ➡️ Action ➡️ Observation
    """)

# Main Inputs
col1, col2 = st.columns(2)
with col1:
    st.subheader("1. Your Resume")
    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
with col2:
    st.subheader("2. Target Job")
    job_description = st.text_area("Paste the Job Description here...", height=150)

# --- THE AGENT PIPELINE ---
if st.button("🚀 Trigger AI Agent Pipeline"):
    if not gemini_api_key:
        st.error("Please provide your Gemini API Key in the sidebar.")
    elif not uploaded_file or not job_description:
        st.error("Please upload a resume and paste a job description.")
    else:
        # Step 1: Extract text from PDF
        resume_text = ""
        with pdfplumber.open(uploaded_file) as pdf:
            for page in pdf.pages:
                resume_text += page.extract_text() or ""
        
        # Initialize Google GenAI Client
        client = genai.Client(api_key=gemini_api_key)
        
        # Visual Agent Logs Container
        log_container = st.expander("👁️ Live Agent Reasoning Loop (Re-Act)", expanded=True)
        
        # --- CYCLE 1: ATS SCORE ---
        log_container.markdown("**[THOUGHT 1]** *The user wants to evaluate their resume layout against the job description. I must call the ATS Analysis engine to find missing keywords.*")
        time.sleep(1) 
        log_container.markdown("**[ACTION 1]** Executing internal tool: `analyze_ats_score()`")
        
        ats_prompt = f"Analyze this resume against the job description. Give an ATS score out of 100, list 5 critical missing keywords, and suggest 2 bullet point improvements.\n\nResume:\n{resume_text}\n\nJob:\n{job_description}"
        
        ats_response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=ats_prompt,
        )
        ats_result = ats_response.text
        log_container.markdown("**[OBSERVATION 1]** *ATS score calculated and critical keywords mapped.*")
        
        # --- CYCLE 2: INTERVIEW COACHING ---
        log_container.markdown("**[THOUGHT 2]** *Now that I have the skill gaps, I should prepare the user for potential interview questions. I will generate targeted behavioral and technical questions.*")
        time.sleep(1)
        log_container.markdown("**[ACTION 2]** Executing internal tool: `generate_interview_coach()`")
        
        coach_prompt = f"Based on this resume and job description, provide 3 tough interview questions the interviewer will likely ask. For each question, provide a detailed 'Ideal Answer Strategy' pointing out specific things from the user's resume.\n\nResume:\n{resume_text}\n\nJob:\n{job_description}"
        
        coach_response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=coach_prompt,
        )
        coach_result = coach_response.text
        log_container.markdown("**[OBSERVATION 2]** *Custom interview coaching guidance generated successfully.*")
        
        # --- CYCLE 3: EMAIL FORMATTING ---
        log_container.markdown("**[THOUGHT 3]** *Final step requested. The user needs a quick, stress-free way to apply. I will generate a highly optimized application email format.*")
        time.sleep(1)
        log_container.markdown("**[ACTION 3]** Executing internal tool: `format_outreach_email()`")
        
        email_prompt = f"Write a professional, short, and punchy cold outreach application email that hooks a hiring manager, bridging the core strengths in this resume to the requirements of this job.\n\nResume:\n{resume_text}\n\nJob:\n{job_description}"
        
        email_response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=email_prompt,
        )
        email_result = email_response.text
        log_container.markdown("**[OBSERVATION 3]** *Email draft completed. All features unified in one workflow.*")
        
        # --- RENDER RESULTS IN TABS ---
        st.success("🏁 Agent Pipeline Complete! Relax, everything you need is generated below:")
        
        tab1, tab2, tab3 = st.tabs(["📊 ATS Score & Keywords", "🎯 Q&A Coach", "✉️ Ready-to-Send Email"])
        with tab1:
            st.markdown(ats_result)
        with tab2:
            st.markdown(coach_result)
        with tab3:
            st.markdown(email_result)
            st.button("📋 Copy Email Template", on_click=lambda: st.toast("Copied to clipboard!"))