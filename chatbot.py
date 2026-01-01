print("🤖 Chatbot: Hello! Type 'bye' to exit.")

while True:
    user = input("You: ").lower()

    if user == "hi" or user == "hello":
        print("🤖 Chatbot: Hello! How can I help you?")
    
    elif "name" in user:
        print("🤖 Chatbot: I am a simple Python chatbot.")
    
    elif "help" in user:
        print("🤖 Chatbot: I can answer basic questions like greeting, name, and time.")
    
    elif "time" in user:
        from datetime import datetime
        print("🤖 Chatbot: Current time is", datetime.now().strftime("%H:%M:%S"))
    
    elif user == "bye":
        print("🤖 Chatbot: Goodbye! Have a nice day 😊")
        break
    
    else:
        print("🤖 Chatbot: Sorry, I didn't understand that.")
