import streamlit as st
import speech_recognition as sr
import nltk
from nltk.chat.util import Chat, reflections

# Sample chatbot pairs
pairs = [
    ["hi", "hello! How can I help you today?"],
    ["what is your name?", "I'm your friendly chatbot."],
    ["bye", "Goodbye! Have a great day!"]
]

chatbot = Chat(pairs, reflections)

# Function to transcribe speech to text
def transcribe_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("Listening... Please speak now.")
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio)
            st.success(f"You said: {text}")
            return text
        except sr.UnknownValueError:
            st.error("Sorry, I couldn't understand the audio.")
        except sr.RequestError:
            st.error("Speech recognition service is unavailable.")
    return ""

# Streamlit UI
st.title("🗣️ Speech-Enabled Chatbot")

input_mode = st.radio("Choose input mode:", ["Text", "Speech"])

if input_mode == "Text":
    user_input = st.text_input("Type your message:")
    if user_input:
        response = chatbot.respond(user_input)
        st.write(f"🤖 Chatbot: {response}")

elif input_mode == "Speech":
    if st.button("Start Listening"):
        spoken_text = transcribe_speech()
        if spoken_text:
            response = chatbot.respond(spoken_text)
            st.write(f"🤖 Chatbot: {response}")
