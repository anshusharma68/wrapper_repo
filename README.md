```
wrapper_project/
│
├── .env                  # Stores your Gemini API key
├── app.py                # Streamlit application
├── requirements.txt      # Python dependencies
├── README.md             # Project description and instructions
│
└── edugen/               # Package folder for AI wrapper
    ├── __init__.py       # Makes 'edugen' a Python package
    └── wrapper.py        # Main wrapper class using Gemini API

```
# EduGen - Generative AI Wrapper for Teachers

## Overview
EduGen is a Python-based Generative AI wrapper that allows teachers to:
- Generate quizzes
- Summarize lecture notes
- Create lesson plans  

It uses **Google Gemini API (Gemini 2.5 Flash)** and **Streamlit** for a simple GUI.

---

## Features
1. **Generate Quiz**  
   Input a topic and difficulty level to get multiple-choice questions.

2. **Summarize Notes**  
   Paste lecture notes and get a short, medium, or long summary.

3. **Create Lesson Plan**  
   Provide topic, duration, and learning objectives to generate a structured lesson plan.

---

## Installation
1. Clone the repository.  
2. Install dependencies:
```bash
pip install -r requirements.txt
