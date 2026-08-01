# ⚡ ResumeIQ — AI Resume Intelligence & ATS Analyzer

ResumeIQ is a modern, high-performance web application that evaluates candidate resumes against target job descriptions using **Groq LPUs (Llama-3.3-70B)** and **PDF text extraction**. Built with Python, Streamlit, and enhanced with GSAP animations and Glassmorphism UI styling.

---

## ✨ Features

- 📄 **PDF Text Parsing:** Reads and extracts raw text cleanly using `pdfplumber`.
- ⚡ **Lightning-Fast AI Matching:** Leverages Groq's Low-Latency Processing Units (LPU) running `llama-3.3-70b-versatile` for sub-second analysis.
- 🎯 **ATS Keyword Gap Analysis:** Identifies matching skills and flags critical missing keywords.
- 🎨 **Glassmorphism & GSAP UI:** Features custom CSS themes, ambient background radial gradients, and animated conic match gauges.
- 💡 **AI Career Coach Recommendations:** Provides structured, prioritized tips to help candidates tailor their resumes for specific job descriptions.
- 🔒 **Privacy-First:** Processed session data remains strictly in-memory without persistent storage.

---

## 🛠️ Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Frontend UI** | [Streamlit](https://streamlit.io/) + Custom Glassmorphism CSS |
| **Animations** | [GSAP (GreenSock Animation Platform)](https://greensock.com/gsap/) |
| **PDF Extraction** | [`pdfplumber`](https://github.com/jsvine/pdfplumber) |
| **AI / LLM Engine** | [Groq API](https://groq.com/) (`llama-3.3-70b-versatile`) |
| **Environment Config** | `python-dotenv` |

---


