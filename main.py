import groq
import os
import streamlit as st
from datetime import datetime

# Initialize Groq client
client = groq.Client(api_key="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")

def ask_agent(task):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a Daily Planner & Reminder Agent. Help the user create plans, organize tasks, and generate reminders."},
            {"role": "user", "content": task},
        ]
    )
    return response.choices[0].message.content

def main():
    st.title("Daily Planner & Reminder AI Agent")
    st.write("Enter your tasks or plans below. The AI agent will help you organize and remind you.")

    user_input = st.text_area("Your task or query:", height=100)

    if st.button("Ask Agent"):
        if user_input.strip() == "":
            st.warning("Please enter a task or query.")
        else:
            with st.spinner("Talking to the AI agent..."):
                result = ask_agent(user_input)
            st.subheader("Agent Response:")
            st.write(result)

if __name__ == "__main__":
    main()
