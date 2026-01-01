# AI Resume Analyzer App - Reliable Text Output Version (January 2026)
# Now outputs clean, readable text instead of JSON - no more parsing errors!
# Uses the latest stable fast model: gemini-2.5-flash (widely available and reliable)
# Beautiful structured display with headings, bullets, and progress bar

import streamlit as st
import google.generativeai as genai
import PyPDF2

# Page Config
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional look
st.markdown("""
<style>

/* ===== Global ===== */
html, body, [class*="css"] {
    font-family: 'Inter', 'Segoe UI', sans-serif;
}

.stApp {
    background: linear-gradient(180deg, #f5f3ff 0%, #faf5ff 100%);
}

/* ===== Headings ===== */
h1 {
    font-size: 2.4rem;
    font-weight: 700;
    color: #4C1D95;
}

h2 {
    font-size: 1.7rem;
    font-weight: 600;
    color: #5B21B6;
}

h3 {
    font-size: 1.2rem;
    font-weight: 600;
    color: #6D28D9;
}

/* ===== Main Content Cards ===== */
.block-container {
    padding-top: 2rem;
}

div[data-testid="stMarkdown"] {
    background: #ffffff;
    padding: 1.8rem;
    border-radius: 18px;
    border: 1px solid #ede9fe;
    box-shadow: 0 25px 45px rgba(76, 29, 149, 0.08);
    margin-top: 1.5rem;
}

/* ===== Buttons ===== */
.stButton > button {
    background: linear-gradient(135deg, #6D28D9, #4C1D95);
    color: #000000;
    border: none;
    padding: 0.65rem 1.7rem;
    border-radius: 12px;
    font-weight: 600;
    font-size: 0.95rem;
    letter-spacing: 0.3px;
    transition: all 0.25s ease;
    box-shadow: 0 10px 24px rgba(109, 40, 217, 0.35);
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 14px 30px rgba(109, 40, 217, 0.45);
}

/* ===== Sidebar ===== */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #4C1D95, #6D28D9);
    color: #000000;
}

section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] label {
    color: #000000;
}

section[data-testid="stSidebar"] .stTextInput input {
    border-radius: 10px;
    border: none;
}

/* ===== File Uploader ===== */
div[data-testid="stFileUploader"] {
    background: #faf5ff;
    border: 2px dashed #c4b5fd;
    padding: 1.2rem;
    border-radius: 16px;
}

/* ===== Progress Bar ===== */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #000000, #000000);
    border-radius: 10px;
}

/* ===== Alerts ===== */
.stAlert {
    border-radius: 14px;
    font-weight: 500;
}

/* ===== Footer ===== */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)



# Sidebar
with st.sidebar:
    st.header("🔑 Gemini API Key")
    api_key = st.text_input(
        "Enter your Google Gemini API Key:",
        type="password",
        placeholder="Paste here",
        help="Free key: https://aistudio.google.com/app/apikey"
    )
    
    if api_key:
        st.success("API Key loaded ✅")
    else:
        st.warning("Enter key to analyze")
    
    st.markdown("---")
    st.header("ℹ️ Info")
    st.markdown("""
    **Model:** `gemini-2.5-flash` (stable, fast, reliable in 2026)
    
    Outputs clean text – no JSON issues!
    """)

    # Debug button to list models
    if st.button("🔍 List Available Models"):
        with st.spinner("Fetching..."):
            try:
                models = [m for m in genai.list_models() if "generateContent" in m.supported_generation_methods]
                model_list = "\n".join([f"- {m.name}" for m in models])
                st.code(model_list, language="text")
            except Exception as e:
                st.error(f"Error: {str(e)}")

st.title("📄 AI Resume Analyzer")
st.subheader("Get professional text feedback + ATS score on your resume")

if not api_key:
    st.info("👈 Enter your API key in the sidebar")
    st.stop()

# Configure Gemini
try:
    genai.configure(api_key=api_key)
except Exception as e:
    st.error(f"Invalid key: {str(e)}")
    st.stop()

# Use stable fast model as of Jan 2026
MODEL_NAME = "gemini-2.5-flash"

try:
    model = genai.GenerativeModel(MODEL_NAME)
    st.sidebar.success(f"Model: {MODEL_NAME}")
except Exception as e:
    st.error(f"Model load failed: {str(e)}")
    st.stop()

# PDF Text Extraction
def extract_text_from_pdf(uploaded_file):
    try:
        pdf_reader = PyPDF2.PdfReader(uploaded_file)
        text = ""
        for page in pdf_reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
        return text.strip() or None
    except Exception as e:
        st.error(f"PDF error: {str(e)}")
        return None

# Text-based Analysis
def analyze_resume(resume_text):
    prompt = f"""
    You are an expert HR consultant and ATS specialist with 20+ years experience.
    
    Thoroughly analyze this resume and provide clear, structured feedback in plain text.
    
    Resume:
    {resume_text}
    
    Structure your response exactly like this (use headings and bullets):
    
    ATS Compatibility Score: XX/100
    (Give a brief 1-sentence explanation of the score)
    
    Overall Feedback:
    [2-3 paragraph summary of the resume's quality]
    
    Strengths:
    • Strength 1
    • Strength 2
    • etc. (4-6 points)
    
    Weaknesses:
    • Weakness 1
    • Weakness 2
    • etc. (3-5 points)
    
    Improvement Suggestions:
    • Suggestion 1 (detailed)
    • Suggestion 2
    • etc. (6-10 actionable points)
    
    ATS Score criteria:
    - 90-100: Excellent (highly keyword-optimized, clean format)
    - 70-89: Good (minor issues)
    - 50-69: Average (needs optimization)
    - Below 50: Poor (major ATS problems)
    
    Be honest, constructive, and professional.
    """

    try:
        response = model.generate_content(
            prompt,
            generation_config=genai.GenerationConfig(
                temperature=0.4,
                max_output_tokens=1500
            )
        )
        
        if not response.text:
            st.error("Empty response from Gemini")
            return None
        
        return response.text.strip()
        
    except Exception as e:
        st.error(f"Gemini error: {str(e)}")
        return None

# Upload & Analyze
uploaded_file = st.file_uploader("Upload Resume (PDF only)", type=["pdf"])

if uploaded_file is not None:
    st.info(f"Uploaded: **{uploaded_file.name}** ({uploaded_file.size / 1024:.1f} KB)")
    
    if st.button("🚀 Analyze Resume", type="primary"):
        with st.spinner("Analyzing with Gemini AI..."):
            resume_text = extract_text_from_pdf(uploaded_file)
            if not resume_text:
                st.error("Couldn't extract text. Use a text-based PDF.")
            else:
                raw_feedback = analyze_resume(resume_text)
                if raw_feedback:
                    st.success("Analysis Complete! 🎉")
                    
                    # Extract ATS score for progress bar
                    import re
                    score_match = re.search(r"ATS Compatibility Score:\s*(\d+)", raw_feedback)
                    score = int(score_match.group(1)) if score_match else 75
                    
                    st.header("📊 ATS Compatibility Score")
                    st.progress(score / 100)
                    st.markdown(f"### **{score}/100**")
                    
                    if score >= 90:
                        st.success("Excellent – Highly ATS-friendly!")
                    elif score >= 70:
                        st.success("Good – Minor tweaks needed")
                    elif score >= 50:
                        st.warning("Average – Needs work")
                    else:
                        st.error("Poor – Major revisions required")
                    
                    # Display full formatted feedback
                    st.markdown(raw_feedback)
else:
    st.info("Upload your PDF resume to start!")

st.caption("Built with Streamlit + Google Gemini • No more JSON headaches!")