# Data Analytics Assistant

A clean, beginner-friendly **Data Analytics AI Chatbot & Dashboard** built with **Python**, **Streamlit**, and the **OpenAI API**.

---

## Features

1. **AI Chatbot** — Answer Data Analytics questions in simple English with practical examples in Python, SQL, Excel, and Power BI.
2. **Python Assistant** — Generate commented Python code for data analysis and learn Pandas, NumPy, Matplotlib, and Seaborn.
3. **SQL Assistant** — Generate SQL queries across popular dialects, explain SQL commands with examples, and solve SQL problems step by step.
4. **Data Analysis** — Upload CSV or Excel files (or use the built-in sample dataset) to preview records, detect missing values and duplicates, view statistical summaries, create charts, and optionally request AI-generated insights from aggregate statistics. *(Works even without an API key!)*
5. **Learning Assistant** — Generate Data Analytics interview questions, MCQ quizzes (with answer keys), and step-by-step concept explanations.

---

## Project Structure

```text
AI_STUDY_ASSISTANT/
├── data/
│   ├── .gitkeep
│   └── sample_sales.csv       # Sample dataset (with missing values & duplicates)
├── src/
│   ├── __init__.py
│   ├── config.py              # Loads .env safely with python-dotenv
│   ├── data_analyzer.py       # Pandas/NumPy summaries & Matplotlib/Seaborn charts
│   ├── openai_service.py      # OpenAI API wrapper with streaming & error handling
│   └── prompts.py             # System prompts & prompt builders
├── ui/
│   ├── __init__.py
│   ├── chatbot_page.py        # AI Chatbot page
│   ├── components.py          # Shared UI helpers & reusable chat component
│   ├── data_analysis_page.py  # CSV/Excel analysis & visualizations page
│   ├── learning_page.py       # Interview prep, MCQ quiz & concept tutor
│   ├── python_page.py         # Python Assistant page
│   ├── sql_page.py            # SQL Assistant page
│   └── styles.py              # Custom dashboard CSS
├── .env.example               # Template for environment variables
├── .gitignore                 # Prevents committing .env and local caches
├── app.py                     # Main Streamlit entry point
├── README.md                  # Project documentation
└── requirements.txt           # Python dependencies
```

---

## Setup & Installation

### 1. Create and activate a virtual environment

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure your OpenAI API key securely

Copy `.env.example` to `.env`:

**Windows (PowerShell):**
```powershell
Copy-Item .env.example .env
```

**macOS / Linux:**
```bash
cp .env.example .env
```

Open `.env` and replace the placeholder with your real key:

```env
OPENAI_API_KEY=sk-your-real-api-key-here
OPENAI_MODEL=gpt-4o-mini
```

> **Security Note:** Never commit `.env` to Git or share your API key. `.gitignore` is already configured to exclude `.env` and `.streamlit/secrets.toml`, and the UI only displays a safe configured/missing badge.

### 4. Run the application

```bash
streamlit run app.py
```

The app will open automatically in your browser (typically at `http://localhost:8501`).

---

## Quick Test Without an API Key

You can test the **Data Analysis** page right away without setting an API key by keeping **"Use sample dataset"** checked. It loads `data/sample_sales.csv`, which intentionally includes missing values and duplicate rows so you can verify every quality check, summary table, and chart.
