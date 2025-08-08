"""
Ollama Streaming Chat Application with Thinking UI
"""

import base64
from pathlib import Path
from typing import Dict, List, Tuple, Optional
import streamlit as st
from ollama import chat


# Configuration
class Config:
    PAGE_TITLE = "Ollama Streaming Chat"
    MODEL_NAME = "gpt-oss:20b"
    SYSTEM_MESSAGE = "You are a helpful assistant."


# Utility Functions
def load_logo(path: str) -> str:
    """Load and encode logo as base64."""
    try:
        if Path(path).exists():
            return base64.b64encode(Path(path).read_bytes()).decode()
    except Exception:
        pass
    return ""


def process_stream(stream) -> Tuple[str, str]:
    """Process Ollama streaming response."""
    thinking_content = ""
    response_content = ""
    
    with st.status("Thinking...", expanded=True) as status:
        for chunk in stream:
            message = chunk.get("message", {})
            
            if thinking := message.get("thinking"):
                thinking_content += thinking
            
            if content := message.get("content"):
                response_content += content
        
        if thinking_content:
            status.update(label="Thinking complete!", state="complete", expanded=False)
    
    return thinking_content, response_content


# UI Components
def display_header():
    """Display app header with logos."""
    openai_logo = load_logo("assets/openai.png")
    ollama_logo = load_logo("assets/ollama.png")
    
    openai_img = f'<img src="data:image/png;base64,{openai_logo}" width="40" style="vertical-align: middle; margin-right: 10px;">' if openai_logo else ""
    ollama_img = f'<img src="data:image/png;base64,{ollama_logo}" width="40" style="vertical-align: middle; margin-left: 10px;">' if ollama_logo else ""
    
    st.markdown(f"""
    <div style='text-align: center; margin-bottom: 2rem;'>
        <h1 style='margin-bottom: 1rem;'>
            {openai_img}
            GPT-OSS Chat
            {ollama_img}
        </h1>
        <h4 style='color: #666; margin-top: 0;'>With reasoning on UI! 💡</h4>
    </div>
    """, unsafe_allow_html=True)


def display_message(message: Dict[str, str]):
    """Display a single chat message."""
    role = "user" if message["role"] == "user" else "assistant"
    
    with st.chat_message(role):
        if role == "assistant":
            # Show thinking process if available
            thinking = message.get("thinking")
            if thinking and thinking.strip():
                with st.expander("🧠 Thinking process", expanded=False):
                    st.markdown(thinking)
            
            # Show response
            if content := message.get("content"):
                st.markdown(content)
        else:
            st.markdown(message["content"])


def display_chat_history():
    """Display all chat messages."""
    for message in st.session_state.messages:
        if message["role"] != "system":
            display_message(message)


# Core Chat Logic
@st.cache_resource
def get_chat_model():
    """Get cached chat model function."""
    def chat_fn(messages):
        return chat(
            model=Config.MODEL_NAME,
            messages=messages,
            stream=True,
            think=True
        )
    return chat_fn


def handle_user_input():
    """Process user input and generate response."""
    if user_input := st.chat_input("Type your message here..."):
        # Add user message
        st.session_state.messages.append({
            "role": "user", 
            "content": user_input
        })
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(user_input)
        
        # Generate assistant response
        with st.chat_message("assistant"):
            chat_model = get_chat_model()
            stream = chat_model(st.session_state.messages)
            
            thinking_content, response_content = process_stream(stream)
            
            # Display response with thinking
            if thinking_content and thinking_content.strip():
                with st.expander("🧠 Thinking process", expanded=False):
                    st.markdown(thinking_content)
            
            if response_content:
                st.markdown(response_content)
            
            # Save assistant message
            st.session_state.messages.append({
                "role": "assistant",
                "content": response_content,
                "thinking": thinking_content
            })


# Session Management
def initialize_session():
    """Initialize session state."""
    if "messages" not in st.session_state:
        st.session_state.messages = [{
            "role": "system", 
            "content": Config.SYSTEM_MESSAGE
        }]


# Main Application
def main():
    """Main application entry point."""
    # Setup
    st.set_page_config(
        page_title=Config.PAGE_TITLE, 
        layout="centered"
    )
    initialize_session()
    
    # UI
    display_header()
    display_chat_history()
    handle_user_input()


if __name__ == "__main__":
    main()