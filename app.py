# app.py

import streamlit as st
from edugen.wrapper import EduGenWrapper

st.set_page_config(page_title="EduGen - Free AI Teaching Assistant", layout="centered")
st.title("🎓 EduGen (using Gemini API)")

wrapper = EduGenWrapper()

mode = st.selectbox("Choose Mode:", ["Generate Quiz", "Summarize Notes", "Create Lesson Plan"])

if mode == "Generate Quiz":
    topic = st.text_input("Topic:", "Python List Comprehensions")
    num = st.slider("Number of questions:", 1, 10, 5)
    level = st.selectbox("Difficulty Level:", ["easy", "medium", "hard"])
    if st.button("Generate Quiz"):
        with st.spinner("Generating quiz..."):
            st.write(wrapper.generate_quiz(topic, num, level))

elif mode == "Summarize Notes":
    notes = st.text_area("Paste your notes:")
    length = st.selectbox("Length of summary:", ["short", "medium", "long"])
    if st.button("Summarize"):
        with st.spinner("Summarizing..."):
            st.write(wrapper.summarize_notes(notes, length))

elif mode == "Create Lesson Plan":
    topic = st.text_input("Topic:", "Introduction to Generative AI")
    duration = st.number_input("Duration (minutes):", min_value=10, value=45)
    objectives = st.text_area("Learning Objectives (one per line):")
    if st.button("Create Lesson Plan"):
        obj_list = [o.strip() for o in objectives.splitlines() if o.strip()]
        with st.spinner("Creating lesson plan..."):
            st.write(wrapper.create_lesson_plan(topic, duration, obj_list))
