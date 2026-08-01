import json
import os
import pdfplumber
import streamlit as st
import streamlit.components.v1 as components
from dotenv import load_dotenv
from groq import Groq

# ============================================================
# CONFIGURATION
# ============================================================

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

st.set_page_config(
    page_title="ResumeIQ — AI Resume Analyzer",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ============================================================
# PREMIUM GLOBAL CSS
# ============================================================

st.markdown(
    """
<style>

/* ------------------------------
   IMPORTED FONT
------------------------------ */

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');


/* ------------------------------
   MAIN APP BACKGROUND
------------------------------ */

.stApp {
    background:
        radial-gradient(
            circle at 15% 10%,
            rgba(119, 75, 255, 0.20),
            transparent 28%
        ),
        radial-gradient(
            circle at 85% 20%,
            rgba(0, 229, 255, 0.14),
            transparent 25%
        ),
        radial-gradient(
            circle at 50% 90%,
            rgba(0, 255, 136, 0.08),
            transparent 30%
        ),
        linear-gradient(
            135deg,
            #070711 0%,
            #0b0b19 45%,
            #101022 100%
        );

    color: #f5f5ff;
    font-family: "DM Sans", sans-serif;
}


/* ------------------------------
   REMOVE STREAMLIT DEFAULT SPACE
------------------------------ */

#MainMenu,
footer,
header {
    visibility: hidden;
}

.block-container {
    padding-top: 1.4rem;
    padding-bottom: 4rem;
    max-width: 1250px;
}


/* ------------------------------
   HEADINGS
------------------------------ */

h1, h2, h3 {
    font-family: "Space Grotesk", sans-serif !important;
}

h1 {
    color: #ffffff !important;
}

h2, h3 {
    color: #f3f1ff !important;
}


/* ------------------------------
   GLASS CONTAINERS
------------------------------ */

.glass-card {
    background: rgba(18, 18, 37, 0.68);
    border: 1px solid rgba(255, 255, 255, 0.09);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border-radius: 24px;
    padding: 28px;
    box-shadow:
        0 20px 60px rgba(0, 0, 0, 0.30),
        inset 0 1px 0 rgba(255, 255, 255, 0.04);
}


/* ------------------------------
   INPUT LABELS
------------------------------ */

.stFileUploader label,
.stTextArea label {
    color: #d9d7ee !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
}


/* ------------------------------
   FILE UPLOADER
------------------------------ */

[data-testid="stFileUploaderDropzone"] {
    min-height: 210px;
    background:
        linear-gradient(
            145deg,
            rgba(111, 73, 255, 0.12),
            rgba(0, 219, 255, 0.04)
        ) !important;
    border: 1.5px dashed rgba(143, 111, 255, 0.65) !important;
    border-radius: 20px !important;
    transition: transform 0.3s ease, border 0.3s ease, box-shadow 0.3s ease;
}

[data-testid="stFileUploaderDropzone"]:hover {
    transform: translateY(-3px);
    border-color: rgba(0, 229, 255, 0.85) !important;
    box-shadow: 0 15px 45px rgba(86, 60, 255, 0.18);
}

[data-testid="stFileUploaderDropzone"] button {
    border-radius: 10px !important;
    color: white !important;
    background: linear-gradient(135deg, #6c4cff, #8b5cf6) !important;
    border: none !important;
}


/* ------------------------------
   TEXT AREA
------------------------------ */

.stTextArea textarea {
    min-height: 210px !important;
    color: #f7f6ff !important;
    background: rgba(13, 13, 28, 0.85) !important;
    border: 1px solid rgba(255, 255, 255, 0.10) !important;
    border-radius: 20px !important;
    padding: 18px !important;
    font-size: 0.95rem !important;
    transition: border 0.3s ease, box-shadow 0.3s ease !important;
}

.stTextArea textarea:focus {
    border-color: rgba(122, 92, 255, 0.85) !important;
    box-shadow: 0 0 0 3px rgba(122, 92, 255, 0.14) !important;
}


/* ------------------------------
   PRIMARY BUTTON
------------------------------ */

.stButton {
    display: flex;
    justify-content: center;
}

.stButton button {
    width: 330px;
    height: 58px;
    border: none !important;
    border-radius: 17px !important;
    color: white !important;
    font-family: "Space Grotesk", sans-serif !important;
    font-size: 1.05rem !important;
    font-weight: 700 !important;
    background: linear-gradient(100deg, #6847ff, #9b4dff, #00c8ff) !important;
    background-size: 200% 200% !important;
    box-shadow: 0 14px 45px rgba(101, 70, 255, 0.34) !important;
    transition: transform 0.25s ease, box-shadow 0.25s ease !important;
}

.stButton button:hover {
    transform: translateY(-4px) scale(1.02);
    box-shadow: 0 20px 60px rgba(101, 70, 255, 0.50) !important;
}


/* ------------------------------
   ALERTS
------------------------------ */

[data-testid="stAlert"] {
    border-radius: 16px !important;
}


/* ------------------------------
   RESULT SECTIONS
------------------------------ */

.result-section {
    margin-top: 24px;
    padding: 26px;
    border-radius: 22px;
    background: rgba(17, 17, 34, 0.70);
    border: 1px solid rgba(255, 255, 255, 0.08);
    box-shadow: 0 18px 50px rgba(0, 0, 0, 0.20);
}


/* ------------------------------
   SKILL CHIPS
------------------------------ */

.skill-chip {
    display: inline-block;
    margin: 6px 7px 6px 0;
    padding: 9px 14px;
    border-radius: 999px;
    font-size: 0.88rem;
    font-weight: 600;
    animation: chipIn 0.5s ease both;
}

.skill-found {
    color: #7dffd0;
    background: rgba(0, 255, 151, 0.09);
    border: 1px solid rgba(0, 255, 151, 0.25);
}

.skill-missing {
    color: #ff9cac;
    background: rgba(255, 74, 110, 0.09);
    border: 1px solid rgba(255, 74, 110, 0.24);
}

@keyframes chipIn {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
}


/* ------------------------------
   SUGGESTION CARDS
------------------------------ */

.suggestion-card {
    display: flex;
    align-items: flex-start;
    gap: 15px;
    margin-top: 13px;
    padding: 18px;
    border-radius: 17px;
    background: linear-gradient(135deg, rgba(112, 75, 255, 0.10), rgba(0, 216, 255, 0.04));
    border: 1px solid rgba(150, 130, 255, 0.15);
}

.suggestion-number {
    display: flex;
    align-items: center;
    justify-content: center;
    min-width: 35px;
    height: 35px;
    border-radius: 11px;
    color: white;
    font-weight: 800;
    background: linear-gradient(135deg, #6d4cff, #a04dff);
}

.suggestion-text {
    color: #d8d7e7;
    line-height: 1.65;
}


/* ------------------------------
   RESPONSIVE
------------------------------ */

@media (max-width: 800px) {
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
    .stButton button {
        width: 100%;
    }
}

</style>
""",
    unsafe_allow_html=True,
)


# ============================================================
# ANIMATED HERO
# ============================================================

components.html(
    """
<!DOCTYPE html>
<html>
<head>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<style>
* { box-sizing: border-box; }
body { margin: 0; overflow: hidden; color: white; font-family: "Segoe UI", sans-serif; background: transparent; }
.hero {
    position: relative; overflow: hidden; min-height: 285px; padding: 42px; border-radius: 28px;
    background:
        radial-gradient(circle at 80% 20%, rgba(0, 230, 255, 0.20), transparent 25%),
        radial-gradient(circle at 20% 90%, rgba(132, 72, 255, 0.25), transparent 35%),
        linear-gradient(135deg, #131127, #171332, #0d1d32);
    border: 1px solid rgba(255,255,255,0.10);
    box-shadow: 0 30px 80px rgba(0,0,0,0.30);
}
.badge {
    display: inline-flex; align-items: center; gap: 8px; padding: 8px 13px; border-radius: 100px;
    color: #bcaeff; font-size: 12px; font-weight: 700; letter-spacing: 1px;
    background: rgba(130, 90, 255, 0.12); border: 1px solid rgba(151, 118, 255, 0.30);
}
h1 { margin: 18px 0 10px; font-size: clamp(38px, 6vw, 70px); line-height: 0.98; letter-spacing: -3px; }
.gradient {
    background: linear-gradient(90deg, #ffffff, #b89cff, #56e8ff);
    -webkit-background-clip: text; background-clip: text; color: transparent;
}
.subtitle { max-width: 600px; color: #aaa9c2; font-size: 17px; line-height: 1.6; }
.stats { display: flex; gap: 25px; margin-top: 28px; }
.stat { padding-right: 25px; border-right: 1px solid rgba(255,255,255,0.10); }
.stat:last-child { border: none; }
.stat-number { font-size: 22px; font-weight: 800; color: #ffffff; }
.stat-label { margin-top: 4px; color: #77758e; font-size: 11px; text-transform: uppercase; letter-spacing: 1px; }

/* FLOATING AI ORB */
.orb {
    position: absolute; right: 55px; top: 40px; width: 145px; height: 145px; border-radius: 50%;
    background: radial-gradient(circle at 35% 30%, #d7faff, #5a4cff 28%, #161030 65%);
    box-shadow: 0 0 35px rgba(96, 76, 255, 0.50), 0 0 100px rgba(0, 225, 255, 0.14);
}
.orb-ring {
    position: absolute; right: 25px; top: 15px; width: 195px; height: 195px; border-radius: 50%;
    border: 1px solid rgba(135, 114, 255, 0.35);
}
.orb-ring::after {
    content: ""; position: absolute; width: 9px; height: 9px; top: 20px; left: 15px;
    border-radius: 50%; background: #55eaff; box-shadow: 0 0 15px #55eaff;
}

@media (max-width: 750px) {
    .hero { padding: 30px; min-height: 330px; }
    .orb, .orb-ring { opacity: 0.25; }
    .stats { gap: 12px; }
    .stat { padding-right: 12px; }
}
</style>
</head>
<body>

<div class="hero">
    <div class="badge">⚡ NEXT-GEN CAREER INTELLIGENCE</div>
    <h1>Your resume.<br><span class="gradient">Measured by AI.</span></h1>
    <div class="subtitle">
        Upload your resume, add a target role, and receive an intelligent ATS analysis with skills, keyword gaps, and actionable improvements.
    </div>
    <div class="stats">
        <div class="stat">
            <div class="stat-number">AI</div>
            <div class="stat-label">Powered Analysis</div>
        </div>
        <div class="stat">
            <div class="stat-number">ATS</div>
            <div class="stat-label">Keyword Matching</div>
        </div>
        <div class="stat">
            <div class="stat-number">Instant</div>
            <div class="stat-label">Career Insights</div>
        </div>
    </div>
    <div class="orb-ring"></div>
    <div class="orb"></div>
</div>

<script>
gsap.from(".badge", { y: -15, opacity: 0, duration: 0.7, ease: "power3.out" });
gsap.from("h1", { y: 30, opacity: 0, duration: 1, delay: 0.15, ease: "power4.out" });
gsap.from(".subtitle", { y: 20, opacity: 0, duration: 0.8, delay: 0.4 });
gsap.from(".stat", { y: 15, opacity: 0, stagger: 0.12, duration: 0.6, delay: 0.7 });
gsap.to(".orb", { y: -12, duration: 2.5, repeat: -1, yoyo: true, ease: "sine.inOut" });
gsap.to(".orb-ring", { rotation: 360, duration: 15, repeat: -1, ease: "none" });
</script>

</body>
</html>
""",
    height=310,
)

st.markdown("<div style='height: 25px'></div>", unsafe_allow_html=True)


# ============================================================
# INPUT SECTION
# ============================================================

st.markdown(
    """
<div class="glass-card">
    <h2 style="margin-top: 0; margin-bottom: 5px;">Build Your Analysis</h2>
    <p style="color: #8f8da8; margin-bottom: 24px;">
        Provide your resume and the job you are targeting. ResumeIQ will compare both documents using AI.
    </p>
</div>
""",
    unsafe_allow_html=True,
)

col1, col2 = st.columns(2, gap="large")

with col1:
    st.markdown(
        """
<div style="margin-top: 22px; margin-bottom: 8px;">
    <span style="color: #8f7cff; font-size: 12px; font-weight: 800; letter-spacing: 1.2px;">STEP 01</span>
    <h3 style="margin: 5px 0;">Upload Resume</h3>
    <p style="color: #77758d; font-size: 14px;">PDF format • Your information stays in this session</p>
</div>
""",
        unsafe_allow_html=True,
    )
    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf"],
        label_visibility="collapsed",
    )

with col2:
    st.markdown(
        """
<div style="margin-top: 22px; margin-bottom: 8px;">
    <span style="color: #55dfff; font-size: 12px; font-weight: 800; letter-spacing: 1.2px;">STEP 02</span>
    <h3 style="margin: 5px 0;">Target Job Description</h3>
    <p style="color: #77758d; font-size: 14px;">Paste the complete role description and requirements</p>
</div>
""",
        unsafe_allow_html=True,
    )
    job_desc = st.text_area(
        "Job description",
        height=210,
        placeholder="Paste the target job description here...\n\nInclude responsibilities, required skills, qualifications, and preferred technologies.",
        label_visibility="collapsed",
    )

st.markdown("<div style='height: 25px'></div>", unsafe_allow_html=True)

analyze_clicked = st.button("⚡ Analyze My Resume", type="primary")


# ============================================================
# PDF EXTRACTION
# ============================================================

def extract_pdf_text(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            text += page_text + "\n"
    return text.strip()


# ============================================================
# GROQ ANALYSIS
# ============================================================

def analyze_resume_with_groq(resume_text, job_description):
    if not api_key:
        raise ValueError(
            "GROQ_API_KEY was not found. Add it to your .env file."
        )

    client = Groq(api_key=api_key)

    system_prompt = """
You are ResumeIQ, an expert HR specialist, recruiter, and ATS optimization analyst.
Compare the candidate's resume against the target job description.

Evaluate:
1. Skill overlap
2. Technical keyword coverage
3. Relevant experience
4. Role alignment
5. Missing job requirements
6. Resume improvement opportunities

Return ONLY valid JSON matching exactly this schema:
{
  "match_score": 0,
  "extracted_skills": ["skill"],
  "missing_keywords": ["keyword"],
  "suggestions": ["specific improvement"]
}

Rules:
- match_score must be an integer from 0 to 100
- extracted_skills should contain important skills found in the resume
- missing_keywords should contain relevant skills or keywords from the job description that are absent or weak in the resume
- suggestions must be specific and actionable
- Do not invent experience
- Do not include markdown or code fences outside the JSON object
"""

    user_prompt = f"""
RESUME:
{resume_text}

TARGET JOB DESCRIPTION:
{job_description}
"""

    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        response_format={"type": "json_object"},
        temperature=0.2,
    )

    raw_response = completion.choices[0].message.content
    cleaned_response = (
        raw_response.strip().replace("```json", "").replace("```", "").strip()
    )
    return json.loads(cleaned_response)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def clean_text(text):
    return str(text).replace("<", "").replace(">", "").strip()


def render_skill_chips(skills, chip_class):
    if not skills:
        st.markdown(
            '<p style="color: #77758d;">No items were returned.</p>',
            unsafe_allow_html=True,
        )
        return

    chips = ""
    for skill in skills:
        clean_skill = clean_text(skill)
        chips += f'<span class="skill-chip {chip_class}">{clean_skill}</span>'

    st.markdown(chips, unsafe_allow_html=True)


# ============================================================
# ANIMATED SCORE
# ============================================================

def render_gsap_score(score):
    score = max(0, min(100, int(score)))

    if score >= 80:
        status = "Excellent Match"
        color = "#00f5a0"
        message = "Your profile aligns strongly with this role."
    elif score >= 60:
        status = "Strong Potential"
        color = "#5ee7ff"
        message = (
            "You have a good foundation with clear opportunities to improve."
        )
    elif score >= 40:
        status = "Partial Match"
        color = "#ffbd59"
        message = "Several important requirements need stronger evidence."
    else:
        status = "Needs Improvement"
        color = "#ff5f7a"
        message = "The resume needs significant tailoring for this role."

    score_html = f"""
<!DOCTYPE html>
<html>
<head>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<style>
body {{ margin: 0; color: white; font-family: "Segoe UI", sans-serif; background: transparent; overflow: hidden; }}
.score-panel {{
    position: relative; overflow: hidden; min-height: 310px; padding: 30px; border-radius: 28px;
    background: radial-gradient(circle at 85% 20%, rgba(122, 92, 255, 0.20), transparent 25%), linear-gradient(135deg, #141329, #0d1627);
    border: 1px solid rgba(255,255,255,0.09); box-shadow: 0 25px 70px rgba(0,0,0,0.30);
}}
.score-layout {{ display: flex; align-items: center; justify-content: center; gap: 55px; height: 100%; }}
.circle {{
    position: relative; width: 205px; height: 205px; border-radius: 50%; display: flex; align-items: center; justify-content: center;
    background: conic-gradient({color} 0deg, {color} 0deg, rgba(255,255,255,0.06) 0deg);
    box-shadow: 0 0 45px rgba(100,80,255,0.18);
}}
.circle::before {{ content: ""; position: absolute; width: 176px; height: 176px; border-radius: 50%; background: #111124; }}
.score-content {{ position: relative; z-index: 2; text-align: center; }}
.score-number {{ font-size: 52px; font-weight: 900; letter-spacing: -3px; color: {color}; }}
.score-label {{ margin-top: 4px; color: #77758d; font-size: 11px; font-weight: 800; letter-spacing: 1.5px; text-transform: uppercase; }}
.result-title {{ color: #8f8ca8; font-size: 12px; font-weight: 800; letter-spacing: 1.6px; text-transform: uppercase; }}
.result-status {{ margin: 9px 0; font-size: 35px; font-weight: 850; color: white; }}
.result-message {{ max-width: 370px; color: #9694ab; font-size: 16px; line-height: 1.6; }}
.pulse {{ display: inline-block; width: 8px; height: 8px; margin-right: 8px; border-radius: 50%; background: {color}; box-shadow: 0 0 12px {color}; }}

@media (max-width: 700px) {{
    .score-layout {{ flex-direction: column; gap: 20px; text-align: center; }}
    .score-panel {{ min-height: 500px; }}
}}
</style>
</head>
<body>

<div class="score-panel">
    <div class="score-layout">
        <div class="circle" id="circle">
            <div class="score-content">
                <div class="score-number" id="score">0%</div>
                <div class="score-label">ATS MATCH</div>
            </div>
        </div>
        <div class="result-info">
            <div class="result-title"><span class="pulse"></span>AI EVALUATION</div>
            <div class="result-status">{status}</div>
            <div class="result-message">{message}</div>
        </div>
    </div>
</div>

<script>
const score = {score};
const circle = document.getElementById("circle");
const scoreElement = document.getElementById("score");
const animation = {{ value: 0 }};

gsap.to(animation, {{
    value: score,
    duration: 1.8,
    ease: "power3.out",
    onUpdate: () => {{
        const current = Math.round(animation.value);
        scoreElement.textContent = current + "%";
        const degrees = current * 3.6;
        circle.style.background = `conic-gradient({color} 0deg, {color} ${{degrees}}deg, rgba(255,255,255,0.06) ${{degrees}}deg)`;
    }}
}});

gsap.from(".circle", {{ scale: 0.65, opacity: 0, duration: 0.9, ease: "back.out(1.5)" }});
gsap.from(".result-info", {{ x: 35, opacity: 0, delay: 0.35, duration: 0.8, ease: "power3.out" }});
</script>

</body>
</html>
"""
    components.html(score_html, height=345)


# ============================================================
# ANALYSIS EXECUTION
# ============================================================

if analyze_clicked:
    if not uploaded_file:
        st.warning("Please upload your resume PDF first.")
    elif not job_desc.strip():
        st.warning("Please paste the target job description first.")
    else:
        try:
            with st.spinner(
                "ResumeIQ is reading your profile and comparing it with the target role..."
            ):
                resume_text = extract_pdf_text(uploaded_file)
                if len(resume_text.strip()) < 50:
                    raise ValueError(
                        "Very little text was extracted. The PDF may be scanned or image-based."
                    )

                result = analyze_resume_with_groq(resume_text, job_desc)

            score = result.get("match_score", 0)
            extracted_skills = result.get("extracted_skills", [])
            missing_keywords = result.get("missing_keywords", [])
            suggestions = result.get("suggestions", [])

            st.markdown(
                """
<div style="margin-top: 45px; margin-bottom: 18px;">
    <span style="color: #8e78ff; font-size: 12px; font-weight: 800; letter-spacing: 1.5px;">ANALYSIS COMPLETE</span>
    <h2 style="margin: 7px 0; font-size: 35px;">Your Resume Intelligence Report</h2>
    <p style="color: #85839b;">AI-generated insights based on your resume and target job description.</p>
</div>
""",
                unsafe_allow_html=True,
            )

            # SCORE
            render_gsap_score(score)

            # SKILLS
            skill_col_1, skill_col_2 = st.columns(2, gap="large")

            with skill_col_1:
                st.markdown(
                    """
<div class="result-section">
    <span style="color: #4cffb2; font-size: 12px; font-weight: 800; letter-spacing: 1.3px;">RESUME STRENGTHS</span>
    <h3 style="margin-top: 8px;">🟢 Skills Detected</h3>
    <p style="color: #77758d;">Relevant skills and keywords identified in your resume.</p>
</div>
""",
                    unsafe_allow_html=True,
                )
                render_skill_chips(extracted_skills, "skill-found")

            with skill_col_2:
                st.markdown(
                    """
<div class="result-section">
    <span style="color: #ff6f87; font-size: 12px; font-weight: 800; letter-spacing: 1.3px;">OPPORTUNITY GAPS</span>
    <h3 style="margin-top: 8px;">🔴 Missing Keywords</h3>
    <p style="color: #77758d;">Important job-description terms that may need stronger evidence.</p>
</div>
""",
                    unsafe_allow_html=True,
                )
                render_skill_chips(missing_keywords, "skill-missing")

            # SUGGESTIONS
            st.markdown(
                """
<div class="result-section" style="margin-top: 30px;">
    <span style="color: #a98cff; font-size: 12px; font-weight: 800; letter-spacing: 1.3px;">AI CAREER COACH</span>
    <h2 style="margin-top: 8px;">💡 Recommended Improvements</h2>
    <p style="color: #85839b;">Prioritized changes that could improve your alignment with this role.</p>
</div>
""",
                unsafe_allow_html=True,
            )

            if suggestions:
                for index, tip in enumerate(suggestions, start=1):
                    safe_tip = clean_text(tip)
                    st.markdown(
                        f"""
<div class="suggestion-card">
    <div class="suggestion-number">{index}</div>
    <div class="suggestion-text">{safe_tip}</div>
</div>
""",
                        unsafe_allow_html=True,
                    )
            else:
                st.info("No additional suggestions were returned.")

            # FOOTER
            st.markdown(
                """
<div style="margin-top: 55px; padding-top: 25px; border-top: 1px solid rgba(255,255,255,0.08); text-align: center; color: #55536c; font-size: 13px;">
    ⚡ ResumeIQ • AI-powered resume intelligence
</div>
""",
                unsafe_allow_html=True,
            )

        except json.JSONDecodeError:
            st.error(
                "The AI returned an invalid response format. Please try running the analysis again."
            )
        except Exception as error:
            st.error(f"Analysis could not be completed: {error}")