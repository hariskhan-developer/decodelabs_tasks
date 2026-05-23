# Project 1: Rule-Based AI Chatbot

# Knowledge Base using Dictionary (Hash Map) for O(1) efficiency
responses = {
    "hello": "Hi there! Welcome to DecodeLabs. How can I help you today?",
    "hi": "Hello! Hope you are doing well. What's on your mind?",
    "how are you": "I am a rule-based AI bot, functioning perfectly fine! How about you?",
    "what is ai": "Artificial Intelligence (AI) is the simulation of human intelligence by machines.",
    "bye": "Goodbye! Have a great day ahead.",
    "exit": "Goodbye! Closing the chat session."
}

def chatbot():
    print("🤖 AI Chatbot: Hello! I am a rule-based chatbot. (Type 'exit' to quit)")
    
    # Infinite loop to keep the chat alive until the kill command
    while True:
        # Phase 1: Input & Sanitization
        raw_input = input("You: ")
        clean_input = raw_input.lower().strip()
        
        # Exit Strategy (Kill Command)
        if clean_input == 'exit':
            print("🤖 AI Chatbot:", responses["exit"])
            break
            
        # Phase 2 & 3: Intent Matching & Response Generation using .get() for fallback
        reply = responses.get(clean_input, "I am sorry, I do not understand that. Can you rephrase?")
        print(f"🤖 AI Chatbot: {reply}")

if __name__ == "__main__":
    chatbot()
