from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize the Groq client with your API key
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def chat_with_groq(prompt):
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",  # Updated model name
            messages=[{"role": "user", "content": prompt}],
            temperature=0.7,
            max_tokens=1024,
            top_p=1,
            stream=False
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    print("🤖 Groq Chatbot is ready! Type 'exit' to quit.\n")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["exit", "quit", "bye"]:
            print("Chatbot: Goodbye!")
            break

        reply = chat_with_groq(user_input)
        print("Chatbot:", reply)