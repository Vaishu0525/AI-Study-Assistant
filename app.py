import streamlit as st
from google import genai

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="🎓"
)

st.title("🎓 AI Study Assistant")
st.write("Learn any topic with the help of AI.")

api_key = st.text_input(
    "Enter your Gemini API Key",
    type="password"
)

topic = st.text_area(
    "Enter your topic or question",
    placeholder="Example: Explain Machine Learning in simple words"
)

option = st.selectbox(
    "What do you want AI to generate?",
    [
        "Simple Explanation",
        "Short Notes",
        "Practice Questions",
        "Important Points"
    ]
)

if st.button("✨ Generate"):

    if not api_key:
        st.warning("Please enter your Gemini API key.")

    elif not topic:
        st.warning("Please enter a topic.")

    else:
        try:
            client = genai.Client(api_key=api_key)

            prompt = f"""
            You are an AI study assistant.

            Topic:
            {topic}

            Generate:
            {option}

            Explain everything clearly for a college student.
            Use simple language and useful examples.
            """

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            st.subheader("🤖 AI Result")
            st.write(response.text)

        except Exception as e:
            st.error("Something went wrong.")
            st.write(e)