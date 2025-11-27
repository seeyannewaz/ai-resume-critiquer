# 📃 AI Resume Critiquer

An interactive **Streamlit** app that lets you upload a resume (PDF or TXT) and get AI-powered, structured feedback using OpenAI’s API.

The app is built to be:

- Smart – uses OpenAI’s `gpt-4o-mini` model for detailed feedback  
- Targeted – can tailor advice to a specific job role  
- Friendly – modern UI with a colorful animated background and “glass” effect  
- Modern – uses **uv** for fast, reproducible Python environments

---

## Tech Stack

- **Python** (project tested and intended for **3.12**)
- **[uv](https://github.com/astral-sh/uv)** for environment & dependency management
- **Streamlit** for the web UI
- **OpenAI Python SDK** for LLM calls
- **PyPDF2** for PDF text extraction
- **python-dotenv** for environment variables

---

## Prerequisites (Before You Start)

You should have:

1. **Git** installed  
   - Check:  
     ```bash
     git --version
     ```

2. **uv** installed  
   - Installation instructions: https://github.com/astral-sh/uv  
   - Check:  
     ```bash
     uv --version
     ```

3. A **Python runtime** installed on your system  
   - The project is designed to use **Python 3.12** internally.  
   - You can still keep **3.14** or any other version as your “main” desktop Python — uv will isolate the project’s version.

4. An **OpenAI API key**  
   - From your OpenAI account: https://platform.openai.com/

---

## Quick Start – All Steps End to End

Below is a **step-by-step** guide from zero to running the app.

---

### 🔹 Step 1 – Clone the Repository

Open a terminal (PowerShell / Command Prompt / macOS Terminal) and run:

```bash
git clone https://github.com/seeyannewaz/AI_RESUME_CRITIQUER.git
cd AI_RESUME_CRITIQUER
```

### 🔹 Step 2 – Pin the Python Version for This Project (3.12)

```bash
uv python pin 3.12
```

(Optional) Confirm that the Python version is 3.12

```bash
uv run python --version
```

### 🔹 Step 3 – Create Your .env File With OpenAI API Key

### 🔹 Step 4 – Install Dependencies With uv

```bash
uv add streamlit openai PyPDF2 python-dotenv
```

### 🔹 Step 5 – Run the Streamlit App

```bash
uv run streamlit run main.py
```

### 🔹 Step 6 – open the Local URL in your browser