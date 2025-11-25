# 🚀 AI Resume ATS Scanner & Optimizer

A privacy-focused, AI-powered tool that helps job seekers optimize their resumes for Applicant Tracking Systems (ATS).

Built with **Python**, **Streamlit**, and **Local LLMs (Llama 3)**, this application analyzes your resume against specific job descriptions to provide a match score, identify missing keywords, and generate a tailored professional summary—all running locally on your machine to ensure data privacy.

---

## 📸 Screenshots
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/79348c45-367c-4577-9f9c-1d21d8ff834d" />


---

## ✨ Features

- **📄 PDF Parsing:** Instantly extracts text from PDF resumes using `pdfplumber`.
- **🤖 Local AI Intelligence:** Uses **Llama 3** (via Ollama) to understand context, not just keyword matching.
- **📊 Smart Scoring:** Generates a 0-100% match score based on semantic relevance to the Job Description (JD).
- **🔍 Gap Analysis:** Identifies specific hard and soft skills missing from your resume.
- **✍️ Auto-Tailoring:** Rewrites your "Professional Summary" to align perfectly with the target role.
- **🔒 Privacy First:** Your personal data never leaves your computer; everything is processed locally via Docker.

---

## 🛠️ Tech Stack

- **Frontend:** [Streamlit](https://streamlit.io/) (Python)
- **AI Orchestration:** [LangChain](https://www.langchain.com/)
- **LLM Engine:** [Ollama](https://ollama.com/) (Running **Llama 3**)
- **Containerization:** Docker
- **PDF Processing:** pdfplumber

---

## 🚀 Getting Started

Follow these instructions to set up the project on your local machine.

### Prerequisites
- Python 3.10 or higher
- Docker Desktop (Installed and Running)

### 1. Clone the Repository
```bash
git clone [https://github.com/yourusername/ai-resume-optimizer.git](https://github.com/yourusername/ai-resume-optimizer.git)
cd ai-resume-optimizer
