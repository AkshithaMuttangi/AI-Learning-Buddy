import streamlit as st
import google.generativeai as genai

# Configure Gemini API


genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

# Load Gemini model
model = genai.GenerativeModel("gemini-3.5-flash")

# Configure page
st.set_page_config(
    page_title="AI Learning Buddy",
    page_icon="🎓",
    layout="centered"
)

st.title("GanikAi - AI Learning Buddy")
st.write("Learn any topic with the help of AI!")

# User input
topic = st.text_input("📚 Enter a Topic")

activity = st.selectbox(
    "Choose an Activity",
    [
        "Explain Concept",
        "Real-Life Example",
        "Generate Quiz",
        "Ask Anything"
    ]
)

generate = st.button("🚀 Generate")
# Generate AI response
if generate:

    # Check if topic is empty
    if topic.strip() == "":
        st.warning("⚠️ Please enter a topic.")
    else:

        # Create prompt based on selected activity
        if activity == "Explain Concept":
            prompt = f"Explain {topic} in simple language for a beginner."

        elif activity == "Real-Life Example":
            prompt = f"Give one simple real-life example of {topic}."

        elif activity == "Generate Quiz":
            prompt = f"Create 5 multiple-choice questions on {topic} with answers."

        else:
            prompt = topic

        # Send prompt to Gemini
        response = model.generate_content(prompt)

        # Display the response
        st.subheader("📖 AI Response")
        st.write(response.text)
