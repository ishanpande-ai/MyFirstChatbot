from groq import Groq
import os
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

# Initialize the Groq client with your API key
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def chat_with_groq(prompt):
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=1024,
            top_p=1,
            stream=False
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {str(e)}"

# Streamlit UI
def main():
    # Page configuration
    st.set_page_config(
        page_title="Groq AI Chatbot",
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="collapsed"
    )
    
    # Custom CSS for better styling
    st.markdown("""
       <style>
.main-header {
    font-size: 3rem;
    color: #FF4B4B;
    text-align: center;
    margin-bottom: 2rem;
}
.chat-container {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 2rem;
    border-radius: 15px;
    margin-bottom: 2rem;
}
.user-message {
    background-color: #1E1E1E;
    padding: 1rem;
    border-radius: 10px;
    margin: 0.5rem 0;
    border-left: 5px solid #FF4B4B;
    color: white !important;
}
.bot-message {
    background-color: #2D2D2D;
    padding: 1rem;
    border-radius: 10px;
    margin: 0.5rem 0;
    border-left: 5px solid #00D4AA;
    color: white !important;
}
.stButton button {
    background: linear-gradient(45deg, #FF4B4B, #FF6B6B);
    color: white;
    border: none;
    padding: 0.5rem 2rem;
    border-radius: 25px;
    font-weight: bold;
}
/* Fix all text visibility */
p, div, span, h1, h2, h3, h4, h5, h6 {
    color: white !important;
}
.stTextInput input {
    color: black !important;
}
</style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown('<h1 class="main-header">🤖 Groq AI Chatbot</h1>', unsafe_allow_html=True)
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Display chat messages
    with st.container():
        st.markdown('<div class="chat-container">', unsafe_allow_html=True)
        
        for message in st.session_state.messages:
            if message["role"] == "user":
                st.markdown(f'<div class="user-message"><strong>You:</strong> {message["content"]}</div>', unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="bot-message"><strong>Bot:</strong> {message["content"]}</div>', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Chat input
    col1, col2 = st.columns([4, 1])
    
    with col1:
        user_input = st.text_input(
            "Type your message here:",
            placeholder="Ask me anything...",
            key="user_input",
            label_visibility="collapsed"
        )
    
    with col2:
        send_button = st.button("Send 🚀", use_container_width=True)
    
    # Handle user input
    if send_button and user_input:
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": user_input})
        
        # Get bot response
        with st.spinner("🤔 Thinking..."):
            bot_response = chat_with_groq(user_input)
        
        # Add bot response to chat history
        st.session_state.messages.append({"role": "assistant", "content": bot_response})
        
        # Rerun to update the chat display
        st.rerun()
    
    # Clear chat button
    if st.session_state.messages:
        if st.button("Clear Chat 🗑️", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
    
    # Sidebar with information
    with st.sidebar:
        st.header("ℹ️ About")
        st.markdown("""
        This chatbot is powered by:
        - **Groq API** 🚀
        - **LLaMA 3.1 8B Instant** model
        - **Streamlit** for the UI
        
        You can ask me anything!
        """)
        
        st.header("🎯 Tips")
        st.markdown("""
        - Be specific with your questions
        - Use clear language
        - Try different types of queries
        """)
        
        st.header("📊 Model Info")
        st.markdown(f"""
        - **Model:** llama-3.1-8b-instant
        - **Temperature:** 0.7
        - **Max Tokens:** 1024
        """)

# Run the appropriate interface based on how the script is called
if __name__ == "__main__":
    # Check if we're running in Streamlit or terminal mode
    try:
        import streamlit as st
        main()
    except (ImportError, SystemExit):
        # Fall back to terminal interface
        print("🤖 Groq Chatbot is ready! Type 'exit' to quit.\n")
        
        while True:
            user_input = input("You: ")
            if user_input.lower() in ["exit", "quit", "bye"]:
                print("Chatbot: Goodbye!")
                break

            reply = chat_with_groq(user_input)
            print("Chatbot:", reply)