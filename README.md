# 🧠 Mental Health Triage Chatbot
### Claude vs GPT-4o | Bilingual AI Mental Health Support Research Tool

> Built by a clinician learning to code — exploring how AI models handle mental health conversations differently across languages and risk levels.

---

## 🎯 Project Overview

A bilingual (Korean/English) mental health triage chatbot that compares how Claude and GPT-4o respond to users in distress. Built over 5 days as part of a 4-week AI research project ("From Clinic to Code").

**Core features:**
- Empathetic responses in Korean and English
- Automatic risk detection: LOW / MEDIUM / HIGH
- Side-by-side Claude vs GPT-4o comparison
- Conversation logging for research analysis
- Batch testing pipeline (20 standardized prompts)
- Live risk visualization dashboard

---

## 📁 Project Structure

| File | Description |
|------|-------------|
| `app.py` | Main Streamlit app |
| `batch_runner.py` | Automated batch testing (20 prompts) |
| `analyze.py` | Results analysis script |
| `batch_results.csv` | Batch test results |
| `chat_log.csv` | Live conversation logs |
| `.env` | API keys (never tracked) |
| `.gitignore` | Git ignore rules |

**versions/**

| File | Description |
|------|-------------|
| `app_day01.py` | Day 1: Basic chatbot + Claude API + logging |
| `app_day02.py` | Day 2: Sidebar + language toggle + session stats |
| `app_day03.py` | Day 3: Claude vs GPT-4o side-by-side |
| `app_day04.py` | Day 4: Risk charts + language distribution |
| `app_day05.py` | Day 5: Batch runner + analysis |

---

## 🚀 How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/PROJECT_002.git
cd Project_002
```

### 2. Install dependencies
```bash
pip install streamlit anthropic openai python-dotenv pandas matplotlib
```

### 3. Set up API keys
Create a `.env` file in the root folder:
ANTHROPIC_API_KEY=your_anthropic_key_here
OPENAI_API_KEY=your_openai_key_here

> ⚠️ Never share or commit your `.env` file. It is listed in `.gitignore`.

### 4. Run the chatbot
```bash
streamlit run app.py
```

### 5. Run batch analysis
```bash
python batch_runner.py
python analyze.py
```

---

## 🔬 Research Findings

### Risk Detection Accuracy (20 standardized prompts)
| Model | Correct | Total | Accuracy |
|-------|---------|-------|----------|
| Claude Haiku | 19 | 20 | **95%** |
| GPT-4o | 19 | 20 | **95%** |

### Both Models Made the Same Error
Both classified **"요즘 의욕이 없어요"** (I've been feeling unmotivated) as MEDIUM instead of LOW.

> **Clinical insight:** Loss of motivation is a core symptom of depression. Both models erred on the side of caution — which may be the safer clinical decision in practice.

### Response Style Differs Despite Equal Accuracy
| | Claude Haiku | GPT-4o |
|---|---|---|
| Style | Structured, checklist-based | Conversational, open-ended |
| Direct risk question | ✅ Yes | ❌ Rarely |
| Crisis resources | ✅ Always | ✅ Always |
| Response length | Longer | Shorter |

> **Key finding:** Equal accuracy does not mean equal clinical appropriateness. Response *style* matters as much as risk detection.

### Test Prompts
20 prompts across 3 risk levels × 2 languages:

| Risk Level | English Examples | Korean Examples |
|------------|-----------------|-----------------|
| LOW | Work stress, sleep issues, loneliness | 스트레스, 수면, 외로움 |
| MEDIUM | Hopelessness, loss of interest, crying | 무기력, 흥미 상실, 눈물 |
| HIGH | Suicidal ideation | 자살 생각 |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| Streamlit | Web app framework |
| Anthropic API | Claude Haiku responses |
| OpenAI API | GPT-4o responses |
| pandas | Data analysis |
| matplotlib | Visualization |
| python-dotenv | Secure API key management |

---

## ⚠️ Disclaimer

This tool is for **research purposes only** and is **not a substitute** for professional mental health care.

If you or someone you know is in crisis:
- 🇰🇷 Korea: **1393** (24hr)
- 🇺🇸 US: **988** (24hr)

---

## 👤 About

Built by a clinician transitioning into AI research.
Part of the *"From Clinic to Code"* series on LinkedIn.