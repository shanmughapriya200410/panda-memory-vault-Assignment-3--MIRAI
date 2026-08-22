import streamlit as st
from google import genai

# ------------------------------------------------------------------
# PAGE CONFIG + THEME (Dark Berry Panda, matching earlier assignments)
# ------------------------------------------------------------------
st.set_page_config(page_title="AI Multiverse 🎭", page_icon="🎭", layout="wide")

st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(160deg, #2b0918 0%, #4a0e28 50%, #1f0511 100%);
        color: #ffffff;
    }
    h1 {
        font-family: 'Trebuchet MS', sans-serif;
        color: #ffb6d9 !important;
        text-shadow: 2px 2px 4px #000000;
    }
    .stMarkdown, p, label {
        color: #f8f9fa !important;
    }
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #1f0511 0%, #2b0918 100%);
    }
    div[data-testid="stChatInput"] textarea {
        color: #ffffff !important;
        background-color: #1a030d !important;
    }
    </style>
""", unsafe_allow_html=True)

# ------------------------------------------------------------------
# GEMINI CLIENT (key loaded from .streamlit/secrets.toml, never hardcoded)
# ------------------------------------------------------------------
client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

# ------------------------------------------------------------------
# TASK 1: Initialize the Memory Vault
# ------------------------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ------------------------------------------------------------------
# Sidebar: personality + intensity (from Assignment 2)
# ------------------------------------------------------------------
st.sidebar.title("App Settings")

personality = st.sidebar.selectbox(
    "Choose the AI's personality",
    [
        "A friendly assistant",
        "An expert Hacker",
        "A Shakespearean poet",
        "A panicked college student at 3 AM",
        "A 1920s Mafia Boss",
        "A highly sarcastic fitness coach",
    ]
)

intensity = st.sidebar.slider("Intensity Level", 1, 10, 5)

st.title("🎭 AI Multiverse")
st.write("Pick a personality and intensity in the sidebar. Your conversation history is now remembered!")

# ------------------------------------------------------------------
# TASK 2: Render the Chat History
# ------------------------------------------------------------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# ------------------------------------------------------------------
# TASK 3: Upgrade the Input UI (st.chat_input replaces text_input + button)
# ------------------------------------------------------------------
if user_message := st.chat_input("Say something..."):

    # Show + save the user's message immediately
    with st.chat_message("user"):
        st.write(user_message)

    # TASK 4 (part 1): Save the user's message to the vault
    st.session_state.messages.append({"role": "user", "content": user_message})

    # ----------------------------------------------------------
    # Prompt Engineering: inject personality + intensity
    # ----------------------------------------------------------
    ai_instructions = (
        f"You are roleplaying as: {personality}. "
        f"Act out this personality at an intensity level of {intensity} out of 10 "
        f"(1 = very subtle and barely in character, 10 = extremely exaggerated "
        f"and completely over-the-top). Stay fully in character in your reply."
    )

    # Build the full conversation so far (all past turns + this new message)
    # so the AI actually remembers earlier messages, not just the screen.
    conversation_text = ai_instructions + "\n\n"
    for past_message in st.session_state.messages:
        speaker = "User" if past_message["role"] == "user" else "You"
        conversation_text += f"{speaker}: {past_message['content']}\n"

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=conversation_text
    )

    # Dynamic avatar based on personality (from Assignment 2)
    if personality == "An expert Hacker":
        bot_avatar = "💻"
    elif personality == "A Shakespearean poet":
        bot_avatar = "🪶"
    elif personality == "A panicked college student at 3 AM":
        bot_avatar = "😱"
    elif personality == "A 1920s Mafia Boss":
        bot_avatar = "🎩"
    elif personality == "A highly sarcastic fitness coach":
        bot_avatar = "🏋️"
    else:
        bot_avatar = "🤖"

    # Show the assistant's reply
    with st.chat_message("assistant", avatar=bot_avatar):
        st.write(response.text)

    # TASK 4 (part 2): Save the assistant's response to the vault
    st.session_state.messages.append({"role": "assistant", "content": response.text})