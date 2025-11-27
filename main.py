import streamlit as st
import PyPDF2
import io
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# ------------------ Page config & basic styling ------------------ #
st.set_page_config(
    page_title="AI Resume Critiquer",
    page_icon="📃",
    layout="wide",
)

# 🌈 Colorful background + glassmorphism content card
st.markdown(
    """
    <style>
        .stApp {
            background: linear-gradient(135deg, #0f172a, #1d4ed8, #ec4899, #22c55e);
            background-size: 300% 300%;
            animation: bg-pan 18s ease infinite;
            color: #f9fafb;
        }

        @keyframes bg-pan {
            0%   { background-position: 0% 50%; }
            50%  { background-position: 100% 50%; }
            100% { background-position: 0% 50%; }
        }

        .block-container {
            max-width: 1000px;
            padding: 2rem 2.5rem 3rem 2.5rem;
            margin-top: 2rem;
            margin-bottom: 3rem;
            background: rgba(15, 23, 42, 0.88); /* slate-900 with transparency */
            border-radius: 1.5rem;
            box-shadow: 0 24px 60px rgba(15, 23, 42, 0.9);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
        }

        .stButton>button {
            border-radius: 999px;
            padding: 0.6rem 1.6rem;
            font-weight: 600;
            border: 1px solid rgba(148, 163, 184, 0.6);
        }

        .stButton>button:hover {
            transform: translateY(-1px);
            box-shadow: 0 10px 30px rgba(15, 23, 42, 0.6);
        }

        .resume-card {
            background-color: #020617;
            padding: 1.2rem 1.5rem;
            border-radius: 0.75rem;
            border: 1px solid #1f2937;
        }

        /* Make text a bit brighter */
        h1, h2, h3, h4, h5, h6, p, label, span {
            color: #e5e7eb !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ------------------ Layout: sidebar + main ------------------ #
with st.sidebar:
    st.header("⚙️ Settings")
    st.markdown("Tune how you want the feedback to look.")

    feedback_style = st.selectbox(
        "Feedback style",
        ["Balanced", "Very Detailed", "Short & Direct"],
    )

    focus_area = st.multiselect(
        "Extra focus areas (optional)",
        [
            "ATS friendliness",
            "Quantifying impact",
            "Formatting & layout",
            "Bullet point strength",
            "Consistency & grammar",
        ],
        default=["ATS friendliness", "Quantifying impact"],
    )

    st.markdown("---")
    st.markdown("💡 **Tip:** Upload a clean PDF or text version for best results.")

st.title("📃 AI Resume Critiquer")
st.subheader("Upload your resume and get targeted, AI-powered feedback.")

st.markdown(
    "Use this tool to get **clear, actionable suggestions** on how to improve your resume for real-world job applications."
)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    st.error("❌ OPENAI_API_KEY not found. Please add it to your `.env` file.")
    st.stop()

# ------------------ Inputs ------------------ #
col1, col2 = st.columns([2, 1])

with col1:
    uploaded_file = st.file_uploader(
        "📎 Upload your resume (PDF or TXT)",
        type=["pdf", "txt"],
        help="PDF is preferred; make sure the text is selectable.",
    )

    job_role = st.text_input(
        "🎯 Target job role (optional)",
        placeholder="e.g., Data Analyst Intern, Software Engineer, Product Manager",
    )

with col2:
    st.markdown("##### Example roles")
    st.markdown(
        "- Data Analyst (Entry-Level)\n"
        "- Software Engineer Intern\n"
        "- Business Analyst\n"
        "- Marketing Coordinator"
    )

analyze = st.button("🚀 Analyze Resume", use_container_width=True)

# ------------------ Helpers ------------------ #
def extract_text_from_pdf(pdf_file):
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        page_text = page.extract_text() or ""
        text += page_text + "\n"
    return text


def extract_text_from_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        return extract_text_from_pdf(io.BytesIO(uploaded_file.read()))
    return uploaded_file.read().decode("utf-8", errors="ignore")


def build_prompt(file_content: str, job_role: str | None, feedback_style: str, focus_area: list[str]) -> str:
    style_line = {
        "Balanced": "Provide a balanced level of detail: not too long, not too short.",
        "Very Detailed": "Provide thorough, section-by-section feedback with multiple concrete examples.",
        "Short & Direct": "Be concise and direct. Focus only on the highest-impact edits.",
    }[feedback_style]

    focus_line = ""
    if focus_area:
        focus_line = (
            "\nAlso pay special attention to these aspects: "
            + ", ".join(focus_area)
            + "."
        )

    target_line = job_role if job_role else "general job applications"

    return f"""
You are an expert resume reviewer with years of experience in HR and recruitment.

Please analyze this resume and provide constructive feedback.

Focus on the following aspects:
1. Content clarity and impact
2. Skills presentation
3. Experience descriptions
4. Specific improvements for **{target_line}**

{style_line}{focus_line}

Resume content:
\"\"\"{file_content}\"\"\"

Return your response in **clear sections** with headings, bullet points, and very concrete suggestions (e.g., how to rewrite specific lines).
"""


# ------------------ Main logic ------------------ #
if analyze:
    if not uploaded_file:
        st.warning("📂 Please upload a resume file before clicking **Analyze**.")
        st.stop()

    try:
        file_content = extract_text_from_file(uploaded_file)

        if not file_content.strip():
            st.error("⚠️ The file appears to have no extractable text.")
            st.stop()

        with st.expander("📄 Preview extracted resume text (first 800 characters)"):
            preview = file_content[:800]
            st.markdown(
                f"<div class='resume-card'><pre>{preview}</pre></div>",
                unsafe_allow_html=True,
            )
            if len(file_content) > 800:
                st.caption("…truncated preview")

        prompt = build_prompt(file_content, job_role, feedback_style, focus_area)

        client = OpenAI(api_key=OPENAI_API_KEY)

        with st.spinner("Analyzing your resume… this usually takes a few seconds ⏳"):
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are an expert resume reviewer with experience in "
                            "recruiting across multiple industries. You are honest "
                            "but supportive and always provide concrete, practical advice."
                        ),
                    },
                    {"role": "user", "content": prompt},
                ],
                temperature=0.7,
                max_tokens=1200,
            )

        st.success("✅ Analysis complete! Scroll down to review your feedback.")
        analysis = response.choices[0].message.content

        st.markdown("### 🧾 Overall Analysis")
        st.markdown(analysis)

        with st.expander("💡 How to act on this feedback"):
            st.markdown(
                """
                - Start by rewriting your **summary** and top 3–5 bullet points using the suggestions.
                - Add or refine **metrics** (%, $, time saved, volume) to quantify your impact.
                - Make sure your **skills section** matches the tools/technologies relevant to the role.
                - Re-run this tool after edits to see how your resume has improved.
                """
            )

    except Exception as e:
        st.error(f"❌ An error occurred while analyzing your resume: `{str(e)}`")
