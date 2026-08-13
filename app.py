import json
import os
from google import genai
from dotenv import load_dotenv
import streamlit as st

# 1. Load API Key from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# 2. Load College FAQ Data
with open("college_data.json", "r") as file:
    college_knowledge = json.load(file)

# 3. Streamlit App Interface
st.title("🎓 College Portal AI Assistant")
st.write("Ask me anything about admissions, library hours, or exams!")

# 4. User Input Box
user_question = st.text_input("Type your question here:")

if st.button("Ask Bot"):
    if user_question:
        # Pass the college data to Gemini as context
        prompt = f"""
        You are an official AI Assistant for {college_knowledge['college_name']}.
        Use the following college context to answer the student's question clearly and politely.
        If the context doesn't have the answer, politely tell them to contact the college admin desk.
        
        College Data:
        {json.dumps(college_knowledge)}
        
        Student Question: {user_question}
        """

        # Ask Gemini model
        for model in client.models.list():
            print(model.name)
        response = client.models.generate_content(
            model="gemini-3.5-flash", contents=prompt
        )

        st.subheader("Response:")
        st.write(response.text)
    else:
        st.warning("Please type a question first!")