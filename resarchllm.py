import os
import streamlit as st
from groq import Groq

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

DEFAULT_MODEL = "llama-3.3-70b-versatile"
AVAILABLE_MODELS = [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
]
SYSTEM_PROMPT = "You are a helpful research assistant."


def get_api_key(sidebar_key: str) -> str:
    """Resolve the Groq API key from sidebar input, Streamlit secrets, or environment."""
    if sidebar_key and sidebar_key.strip():
        return sidebar_key.strip()

    try:
        secret_key = st.secrets.get("GROQ_API_KEY", "")
        if secret_key:
            return str(secret_key).strip()
    except Exception:
        pass

    return os.getenv("GROQ_API_KEY", "").strip()


def main():
    st.set_page_config(
        page_title="Research Assistant",
        page_icon="🔬",
        layout="centered",
    )

    st.title("🔬 Research Assistant")
    st.caption("Powered by Groq & Streamlit")

    # 1. Sidebar configuration & API key input
    with st.sidebar:
        st.header("Settings")
        sidebar_api_key = st.text_input(
            "Enter Groq API Key",
            type="password",
            help="Or set GROQ_API_KEY in your environment / .env / Streamlit secrets.",
        )

        api_key = get_api_key(sidebar_api_key)
        if api_key and not sidebar_api_key:
            st.success("API key loaded from environment/secrets.")

        model = st.selectbox(
            "Model",
            options=AVAILABLE_MODELS,
            index=AVAILABLE_MODELS.index(DEFAULT_MODEL),
        )
        temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=1.0,
            value=0.3,
            step=0.1,
            help="Lower values produce more focused, deterministic research answers.",
        )

        if st.button("Clear Conversation", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

    if not api_key:
        st.info("Please enter your Groq API key in the sidebar to start.")
        return

    client = Groq(api_key=api_key)

    # 2. Initialize and render chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # 3. Create the chat input bar at the bottom of the screen
    prompt = st.chat_input("What research question can you ask me today?")

    # 4. Call the Groq model when the user submits a prompt
    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    request_messages = [
                        {"role": "system", "content": SYSTEM_PROMPT},
                        *st.session_state.messages,
                    ]
                    response = client.chat.completions.create(
                        model=model,
                        messages=request_messages,
                        temperature=temperature,
                    )
                    reply = response.choices[0].message.content
                    st.markdown(reply)
                    st.session_state.messages.append(
                        {"role": "assistant", "content": reply}
                    )
                except Exception as exc:
                    if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
                        st.session_state.messages.pop()
                    st.error(f"Error generating response: {exc}")


if __name__ == "__main__":
    main()
