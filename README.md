# 🎭 AI Multiverse — Memory Vault

A stateful Streamlit chatbot for the "The Memory Vault" assignment — MirAI School of Technology, AI Builder Track.

This upgrades the Assignment 2 chatbot to remember conversation history across reruns using `st.session_state`, and replaces the old text input + button with Streamlit's native `st.chat_input`.

## 🎥 Screen Recording

▶️ [Watch the demo here]()https://drive.google.com/file/d/1Tfdo3Acs182eXXyCRrjysJTsfJhzDgk_/view?usp=sharing

The recording shows a continuous 3-message conversation where the AI correctly recalls earlier messages, plus a sidebar personality change that does **not** clear the chat history.

## Features
- **Memory Vault (`st.session_state.messages`)**: chat history persists across every script rerun, including sidebar changes
- **Full chat history rendering**: every past message redraws on each rerun via a loop over `st.session_state.messages`
- **`st.chat_input`**: replaces the old `st.text_input` + `st.button("SEND")` combo, using the walrus operator (`:=`)
- **True AI memory**: the full conversation history is sent to Gemini on every request, so the AI itself remembers earlier turns — not just the screen
- **Sidebar controls**: personality dropdown + intensity slider (carried over from Assignment 2), with dynamic avatars per personality

## Tech stack
- [Streamlit](https://streamlit.io/) for the UI
- [Google Gemini API](https://ai.google.dev/) (`google-genai` SDK) for the AI responses

## Run locally

1. Clone this repo and enter the folder
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # Mac/Linux
   ```
3. Install dependencies:
   ```bash
   pip install streamlit google-genai
   ```
4. Add your Gemini API key. Create `.streamlit/secrets.toml` in the project folder:
   ```toml
   GEMINI_API_KEY = "your-api-key-here"
   ```
   Get a free key at [Google AI Studio](https://aistudio.google.com/apikey).
5. Run the app:
   ```bash
   streamlit run app.py
   ```

## Note
`.streamlit/secrets.toml` is excluded via `.gitignore` and is **not** included in this repo — you must supply your own API key to run it locally.
