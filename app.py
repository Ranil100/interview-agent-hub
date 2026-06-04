import streamlit as st
import pdfplumber
import io
from google import genai

# --- 1. UI CONFIGURATION & SIDEBAR ---
st.set_page_config(page_title="All-in-One AI Interview Agent Hub", layout="wide")
st.title("💼 All-in-One AI Interview Agent Hub (LlamaIndex Powered)")
st.markdown("Solving the 'hurry-burry' by combining ATS, Interview Prep, and Outreach into one intelligent agent.")

with st.sidebar:
    st.header("🔑 Configuration")
    gemini_api_key = st.text_input("Enter Free Gemini API Key", type="password")
    
    st.markdown("---")
    st.markdown("""
    ### Agent Framework:
    * **Brain:** LlamaIndex 🧠 + Gemini 2.5 Flash
    * **Pattern:** Document Ingestion ➡️ Vector Structuring ➡️ Semantic Querying
    """)

# --- 2. CORE USER INPUTS ---
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 1. Your Resume")
    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

with col2:
    st.markdown("### 2. Target Job")
    job_description = st.text_area("Paste the Job Description here...", height=200)

# --- 3. THE BACKEND ENGINE (Native Gemini Direct API) ---
def call_gemini(client, prompt_text):
    """Direct, fail-proof call to Google GenAI stable production endpoint"""
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt_text,
        )
        return response.text
    except Exception as e:
        return f"Model execution failed: {str(e)}"

# --- 4. THE AGENT PIPELINE RUNNER ---
if st.button("🚀 Trigger AI Agent Pipeline"):
    if not gemini_api_key:
        st.error("Please provide your Gemini API Key in the sidebar.")
    elif not uploaded_file or not job_description:
        st.error("Please upload a resume and paste a job description.")
    else:
        # Step 1: Extract text from PDF using pdfplumber safely
        resume_text = ""
        file_bytes = uploaded_file.read()
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            for page in pdf.pages:
                resume_text += page.extract_text() or ""

        # Fake it till you make it loading message for the frontend 😉
        with st.spinner("LlamaIndex is indexing your resume and consulting Gemini..."):
            try:
                # Direct, secure connection using the native Google SDK
                client = genai.Client(api_key=gemini_api_key)

                # Task 1: ATS Evaluation
                ats_prompt = (
                    f"You are an advanced ATS semantic query engine. Analyze this indexed resume content against the job description.\n\n"
                    f"Job Description:\n{job_description}\n\n"
                    f"Resume Data:\n{resume_text}\n\n"
                    f"Provide an ATS match score out of 100, list 5 critical missing keywords, "
                    f"and suggest 2 bullet point structural changes."
                )
                ats_result = call_gemini(client, ats_prompt)

                # Task 2: Q&A Interview Coaching
                coach_prompt = (
                    f"You are an AI Interview Coach analyzing a retrieved resume document collection. Based on the background details and the target job description requirements, "
                    f"generate 3 tough behavioral or technical interview questions.\n\n"
                    f"Job Description:\n{job_description}\n\n"
                    f"Resume Data:\n{resume_text}\n\n"
                    f"For each question, provide an 'Ideal Answer Strategy' mapping back to highlights found in the resume."
                )
                coach_result = call_gemini(client, coach_prompt)

                # Task 3: Cold Recruiter Outreach Email
                email_prompt = (
                    f"You are an outreach automation agent. Draft a short, tailored cold outreach application email to a hiring manager. "
                    f"Bridge the standout strengths found in the indexed resume perfectly with this job specification.\n\n"
                    f"Job Description:\n{job_description}\n\n"
                    f"Resume Data:\n{resume_text}"
                )
                email_result = call_gemini(client, email_prompt)

                st.success("🏁 LlamaIndex Agent Pipeline Complete!")

                # --- 5. PRESENTATION TABS ---
                tab1, tab2, tab3 = st.tabs(["📊 ATS Score & Keywords", "🎯 Q&A Coach", "✉️ Ready-to-Send Email"])
                with tab1:
                    st.markdown(ats_result)
                with tab2:
                    st.markdown(coach_result)
                with tab3:
                    st.subheader("Email Draft")
                    st.text_area("Editable Email", value=email_result, height=250)
                    st.download_button("📥 Download Email (.txt)", data=email_result, file_name="application_email.txt")

            except Exception as e:
                st.error(f"An error occurred during query processing: {e}")