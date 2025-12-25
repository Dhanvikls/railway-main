import streamlit as st
from transformers import pipeline

# ------------------------------
# Initialize Chatbot Model
# ------------------------------
chatbot = pipeline("text-generation", model="microsoft/DialoGPT-small")

# ------------------------------
# Streamlit App Configuration
# ------------------------------
st.set_page_config(page_title="AI Chatbot 🤖", layout="centered")

# ------------------------------
# Custom CSS Styling
# ------------------------------
st.markdown("""
    <style>
        body { background-color: #F0F2F6; }
        .main {
            background-color: white;
            padding: 2rem;
            border-radius: 15px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.1);
            max-width: 700px;
            margin: auto;
        }
        .stTextInput>div>div>input {
            border-radius: 10px;
            height: 50px;
            font-size: 16px;
        }
        .user-msg {
            background-color: #DCF8C6;
            padding: 10px 15px;
            border-radius: 12px;
            margin: 8px 0;
            text-align: right;
        }
        .bot-msg {
            background-color: #E8E8E8;
            padding: 10px 15px;
            border-radius: 12px;
            margin: 8px 0;
            text-align: left;
        }
    </style>
""", unsafe_allow_html=True)

# ------------------------------
# Title & Description
# ------------------------------
st.title("💬 AI Chatbot")
st.write("Chat with an AI! Powered by 🤗 Transformers and Streamlit")

# ------------------------------
# Chat History using Session State
# ------------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# ------------------------------
# User Input Section
# ------------------------------
user_input = st.text_input("You:", placeholder="Type your message and press Enter...")

# ------------------------------
# Chatbot Response Logic
# ------------------------------
if user_input:
    response = chatbot(user_input, max_length=100, pad_token_id=50256)
    bot_reply = response[0]['generated_text']

    # Store chat
    st.session_state.history.append({"user": user_input, "bot": bot_reply})

# ------------------------------
# Display Chat Messages
# ------------------------------
st.markdown("<div class='main'>", unsafe_allow_html=True)
for chat in reversed(st.session_state.history):
    st.markdown(f"<div class='user-msg'>{chat['user']}</div>", unsafe_allow_html=True)
    st.markdown(f"<div class='bot-msg'>{chat['bot']}</div>", unsafe_allow_html=True)
st.markdown("</div>", unsafe_allow_html=True)
