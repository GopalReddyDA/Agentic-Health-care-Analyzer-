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

## 📷 Application Preview

### Blood Work Analyzer Dashboard

* Paste a blood report into the application.
* Click **Analyze**.
* AI generates:

  * Health Summary
  * Personalized Indian Diet Plan

> *(Add your project screenshot here)*

---

## 📂 Project Structure

```text
agentic-blood-work-analyzer/
│
├── app.py
├── prompts/
├── agents/
├── utils/
├── assets/
├── .env
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/agentic-blood-work-analyzer.git
```

### Navigate to Project

```bash
cd agentic-blood-work-analyzer
```

### Install Dependencies

```bash
uv sync
```

### Create Environment File

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY
```

### Run the Application

```bash
uv run streamlit run app.py
```



## Example Workflow

```text
Input:
Blood Test Report

↓

Extraction Agent

Hemoglobin → Normal
LDL → High
HDL → Low
Triglycerides → High

↓

Health Analysis Agent

High cholesterol detected.
Increased cardiovascular risk.
Lifestyle changes recommended.

↓

Diet Recommendation Agent

Foods to Eat
• Oats
• Green Vegetables
• Fruits
• Dal
• Brown Rice

Foods to Avoid
• Fried Foods
• Sugary Drinks
• Processed Foods

↓

```

---

## Future Enhancements

* PDF Blood Report Upload
* OCR Support for Scanned Reports
* Health Risk Score
* Exercise Recommendations
* AI Medical Chatbot
* Health Report History
* Download PDF Reports
* Multi-language Support

---

## Disclaimer

This project is developed for **educational and learning purposes only**.

The generated health analysis and diet recommendations are produced by AI and **should not be considered professional medical advice, diagnosis, or treatment**. Always consult a qualified healthcare professional before making any medical decisions.
