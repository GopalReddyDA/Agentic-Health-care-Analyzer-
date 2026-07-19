# Agentic Blood Work Analyzer

An AI-powered Blood Work Analyzer built using **Python**, **LangChain**, **Google Gemini**, and **Streamlit**. This application uses an **Agentic AI workflow** to analyze blood test reports, identify abnormal blood parameters, generate an easy-to-understand health summary, and recommend a personalized Indian diet plan.

---

## Features :
* Analyze blood test reports
* AI-powered health analysis
* Detect High, Low, and Normal blood values
* Generate simple health summaries
* Personalized Indian diet recommendations
* Multi-step Agentic AI workflow
* Interactive Streamlit web application

---

## Tech Stack

* Python
* LangChain
* Google Gemini
* Streamlit
* Agentic AI
* Prompt Engineering
* python-dotenv

---

## How It Works

The application follows a multi-agent workflow to generate accurate and structured results.

```text
Blood Report
      │
      ▼
Extraction Agent
      │
      ▼
Blood Value Analysis
      │
      ▼
Health Summary Agent
      │
      ▼
Diet Recommendation Agent
      │
      ▼
Final Health Report


## Step 1 – Blood Report Extraction

* Reads the blood report
* Extracts blood test values
* Identifies reference ranges
* Detects High, Low, and Normal values

### Step 2 – Health Analysis

* Reviews abnormal blood parameters
* Generates an easy-to-understand health summary
* Explains possible health concerns

### Step 3 – Diet Recommendation

* Suggests healthy Indian foods
* Lists foods to avoid
* Provides a practical diet plan based on the blood report

---

[Application Preview] (https://github.com/GopalReddyDA/Agentic-Health-care-Analyzer-/blob/main/Blood%20Work%20Analysis%20project%20using%20Agentic%20%26%20LangChain.png)


### Run the Application
uv run streamlit run app.py






## Disclaimer

This project is developed for **educational and learning purposes only**.

The generated health analysis and diet recommendations are produced by AI and **should not be considered professional medical advice, diagnosis, or treatment**. Always consult a qualified healthcare professional before making any medical decisions.
