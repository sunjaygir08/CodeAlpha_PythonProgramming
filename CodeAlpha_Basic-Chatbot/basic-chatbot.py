def get_response(user_input):
    user_input = user_input.lower()
    
    if "hello" in user_input or "hi" in user_input:
        return "Hi there! How can I assist you today?"
        
    elif "how are you" in user_input or "status" in user_input:
        return "I'm a simple rule-based chatbot, but I'm functioning perfectly. Thanks for asking!"
        
    elif "name" in user_input:
        return "My name is Codey. What's yours?"
        
    elif "bye" in user_input or "goodbye" in user_input or "exit" in user_input:
        return "EXIT_CHAT"
        
    elif "thank" in user_input:
        return "You're welcome! Happy to help."

    else:
        return "I'm sorry, I don't understand that command. Try something simpler like 'hello' or 'bye'."

def run_chatbot():
    print("================================== Basic Chatbot ==========================================")
    print("Type 'Hello' and 'Hi' to start the conversation or 'bye' or 'exit' to end the conversation.")
    print("-------------------------------------------------------------------------------------------")
    
    while True:
        user_input = input("You: ")
        
        response = get_response(user_input)
        
        if response == "EXIT_CHAT":
            print("Chatbot: Goodbye! Have a great day.")
            break
        else:
            print(f"Chatbot: {response}")

if __name__ == "__main__":
    run_chatbot()