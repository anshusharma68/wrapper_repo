# edugen/wrapper.py

import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

class EduGenWrapper:
    """Wrapper using Google Gemini API (free version, working)."""

    def __init__(self, model_name="gemini-2.5-flash"):
        self.model_name = model_name

    def _generate_response(self, prompt):
        try:
            response = client.models.generate_content(
                model=self.model_name,
                contents=prompt
            )
            return response.text
        except Exception as e:
            return f"⚠️ Error: {e}"

    def generate_quiz(self, topic, num_questions=5, level="medium"):
        prompt = (
            f"Create {num_questions} multiple-choice questions on '{topic}' "
            f"for {level}-level students. Return as numbered list with answers."
        )
        return self._generate_response(prompt)

    def summarize_notes(self, text, length="short"):
        prompt = f"Summarize the following notes in a {length} paragraph:\n\n{text}"
        return self._generate_response(prompt)

    def create_lesson_plan(self, topic, duration=45, objectives=None):
        if objectives:
            objectives_text = "\n".join(f"- {obj}" for obj in objectives)
        else:
            objectives_text = "No objectives provided."
        prompt = (
            f"Create a {duration}-minute lesson plan for the topic '{topic}'.\n"
            f"Learning Objectives:\n{objectives_text}\n"
            "Include: key points, teaching activities, and quick assessments."
        )
        return self._generate_response(prompt)
