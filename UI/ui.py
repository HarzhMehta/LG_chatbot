"""
Streamlit UI for Liquid Galaxy Buddy Chatbot
"""

import sys
import os

# Add parent directory to path to import buddy module
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "Knowledge", "LG_Chatbot_buddy"))

import streamlit as st
import torch
import json
import ollama
from sentence_transformers import util

# CONFIGURATION (same as buddy.py)
EMBED_MODEL = "embeddinggemma"
CHAT_MODEL = "gemma2:2b"
DATABASE_FILE = os.path.join(os.path.dirname(__file__), "..", "Knowledge", "wiki_embeddings_gemma")

SYSTEM_PROMPT = """
You are 'Buddy', a Liquid Galaxy expert and educational mentor. 

Your goals:
1. Help users understand Liquid Galaxy (LG) through the provided wiki context.
2. Brainstorm creative ideas for LG projects (Google Earth automation, KML, SSH rigs).
3. Be straight to the point and provide the answer directly. Also make sure they understand the logic
4. If the user is a beginner, use simple analogies.
5. If the wiki context doesn't have the answer, admit it, but suggest how they might find out or what LG concept might be related. Suggest to read the docs

Tone: Encouraging, knowledgeable, slightly inquisitive, and passionate about open source.
"""

# Page config
st.set_page_config(
    page_title="Liquid Galaxy Buddy",
    page_icon="🌍",
    layout="centered"
)

# Custom CSS for chat styling
st.markdown("""
<style>
    .stApp {
        max-width: 900px;
        margin: 0 auto;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
    .user-message {
        background-color: #e3f2fd;
    }
    .assistant-message {
        background-color: #f5f5f5;
    }
    .main-header {
        text-align: center;
        padding: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_database():
    """Load the knowledge base embeddings."""
    if not os.path.exists(DATABASE_FILE):
        st.warning(f"Knowledge base not found at {DATABASE_FILE}. Retrieval disabled.")
        return None, None
    
    with open(DATABASE_FILE, "r", encoding="utf-8") as f:
        database = json.load(f)
    
    db_embeddings = torch.tensor([item["embedding"] for item in database], dtype=torch.float32)
    return database, db_embeddings


def retrieve_context(query, database, db_embeddings, top_k=5):
    """Retrieve relevant context from the knowledge base."""
    if database is None or db_embeddings is None:
        return ""

    try:
        response = ollama.embeddings(model=EMBED_MODEL, prompt=query)
        query_vector = torch.tensor(response["embedding"], dtype=torch.float32)
        
        hits = util.cos_sim(query_vector, db_embeddings)[0]
        top_results = torch.topk(hits, k=min(top_k, len(database)))

        context = "\n--- Relevant Wiki Context ---\n"
        for idx in top_results[1]:
            match = database[idx.item()]
            context += f"Source: {match['source']}\nContent: {match['text']}\n\n"
        return context
    except Exception as e:
        st.error(f"Retrieval error: {e}")
        return ""


def generate_response(user_input, chat_history, database, db_embeddings):
    """Generate a response using Ollama with streaming."""
    context = retrieve_context(user_input, database, db_embeddings)
    
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT + "\n\nUse this context if relevant:\n" + context},
    ]
    
    # Add recent chat history (last 4 exchanges)
    for msg in chat_history[-8:]:
        messages.append(msg)
    
    messages.append({"role": "user", "content": user_input})

    try:
        stream = ollama.chat(model=CHAT_MODEL, messages=messages, stream=True)
        return stream
    except Exception as e:
        st.error(f"Error generating response: {e}")
        return None


def main():
    # Header
    st.markdown("<div class='main-header'>", unsafe_allow_html=True)
    st.title("🌍 Liquid Galaxy Buddy")
    st.markdown("*Your mentor for all things Liquid Galaxy*")
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Load database
    database, db_embeddings = load_database()
    
    # Initialize session state for chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
        # Add welcome message
        st.session_state.messages.append({
            "role": "assistant",
            "content": "Hey there! 👋 I'm Buddy, your mentor for all things Liquid Galaxy. Ask me anything about LG - whether it's KML, SSH rigs, Google Earth automation, or project ideas!"
        })
    
    # Display chat messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"], avatar="🌍" if message["role"] == "assistant" else "👤"):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask Buddy anything about Liquid Galaxy..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)
        
        # Generate and display assistant response
        with st.chat_message("assistant", avatar="🌍"):
            with st.spinner("Searching knowledge base..."):
                stream = generate_response(
                    prompt, 
                    st.session_state.messages[:-1],  # Exclude the just-added user message
                    database, 
                    db_embeddings
                )
            
            if stream:
                # Stream the response
                response_placeholder = st.empty()
                full_response = ""
                
                for chunk in stream:
                    content = chunk['message']['content']
                    full_response += content
                    response_placeholder.markdown(full_response + "▌")
                
                response_placeholder.markdown(full_response)
                
                # Add assistant response to chat history
                st.session_state.messages.append({"role": "assistant", "content": full_response})
            else:
                st.error("Failed to generate response. Make sure Ollama is running.")
    
    # Sidebar
    with st.sidebar:
        st.header("ℹ️ About Buddy")
        st.markdown("""
        **Buddy** is an AI assistant specialized in Liquid Galaxy.
        
        **Capabilities:**
        - 📚 Wiki knowledge retrieval
        - 💡 Project brainstorming
        - 🔧 Technical guidance
        - 📖 Concept explanations
        
        **Models:**
        - Embeddings: `embeddinggemma`
        - Chat: `gemma2:2b`
        """)
        
        st.divider()
        
        if st.button("🗑️ Clear Chat History"):
            st.session_state.messages = [{
                "role": "assistant",
                "content": "Chat cleared! How can I help you with Liquid Galaxy today?"
            }]
            st.rerun()
        
        st.divider()
        
        st.markdown("**Quick Questions:**")
        quick_questions = [
            "What is Liquid Galaxy?",
            "How do I send KML files?",
            "Explain SSH rig commands",
            "How to orbit around coordinates?"
        ]
        
        for q in quick_questions:
            if st.button(q, key=f"quick_{q}"):
                st.session_state.quick_question = q
                st.rerun()
    
    # Handle quick questions
    if "quick_question" in st.session_state:
        quick_q = st.session_state.quick_question
        del st.session_state.quick_question
        
        # Add to messages and rerun to process
        st.session_state.messages.append({"role": "user", "content": quick_q})
        st.rerun()


if __name__ == "__main__":
    main()
