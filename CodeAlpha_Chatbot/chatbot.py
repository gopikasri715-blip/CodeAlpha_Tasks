

def get_response(user_input):
    msg = user_input.lower().strip()

    # --- Greetings ---
    if msg in ["hello", "hi", "hey", "hii", "helo" , "vanakkam" , "namaste"]:
        return "Hey there! 👋 How can I help you today?"

    # --- How are you ---
    elif msg in ["how are you", "how are you?", "hows it going"]:
        return "I'm doing great, thanks for asking! 😊"

    # --- Name ---
    elif "name" in msg:
        return "I'm PyCoBot — your Python assistant! 🤖"

    # --- What can you do ---
    elif msg in ["what can you do", "help", "options"]:
        return "I can chat with you! Try saying hello, asking how I am, or ask my name or a joke! 😄"

    # --- Age ---
    elif msg in ["how old are you", "what is your age", "your age"]:
        return "I was born when Python was written — so I'm ageless! 😄"

    # --- Creator ---
    elif msg in ["who made you", "who created you", "who built you"]:
        return "I was built by Gopika Sri during the CodeAlpha Python Internship! 💪"

    # --- Favourite language ---
    elif msg in ["favourite language", "your favourite language"]:
        return "Python of course! 🐍 What else could it be?"

    # --- Joke ---
    elif msg in ["tell me a joke", "joke", "say something funny"]:
        return "Why do Python programmers wear glasses? Because they can't C! 😂"
    
    # --- Laugh ---
    elif "haha" in msg or "lol" in msg or "hehe" in msg:
        return "Haha glad you're laughing! 😂 I'm here all day!"
    
    # --- Thanks ---
    elif msg in ["thanks", "thank you", "thankyou" ,"nandri", "shukriya"]:
        return "You're welcome! 😊 Always happy to help!"
   
   #  --- Bye ---
    elif "bye" in msg or "goodbye" in msg:
        return "Goodbye! Have a wonderful day! 👋"

    # --- Default ---
    else:
        return "Hmm, I didn't understand that 🤔 Try saying 'help' to see what I can do!"
    # --- Chatbot Introduction ---
print("=" * 45)
print("       🤖 Welcome to PyCoBot!")
print("=" * 45)
print("  I'm PyCoBot — your Python assistant!")
print("  Type 'help' to see what I can do.")
print("  Type 'bye' to exit.")
print("=" * 45)
print()

# --- Conversation Loop ---
while True:
    user_input = input("You  : ")

    if user_input.strip() == "":
        print("PyCoBot : Please type something! 😄")
        print()
        continue

    response = get_response(user_input)
    print(f"PyCoBot : {response}")
    print()

    if "bye" in user_input.lower() or "goodbye" in user_input.lower():
     break