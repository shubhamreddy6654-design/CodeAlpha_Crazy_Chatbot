import random
import time
print("Chatbot: Hello! Type 'bye' to exit.")

while True:
    user_input = input("You:").lower()
    if user_input == "hello" or user_input == "hi":
        print("Chatbot: Hi there! How can I help you today? ")
    elif user_input == "how are you":
        print("Chatbot:I'm fine ,thanks for asking!")
    elif user_input == "bye":
        print("Chatbot:Goodbye! Have a great day.")
        break
    elif user_input == "explode" or user_input == "Self-destructing":
        print("Chatbot: Oh no, why did you press that button?!")
        for i in range(3,0,-1):
            print(f" Self-destructing in {i}...")
            time.sleep(1)
        print("BOOM! (Just kidding!)")
        break    
    else:
        print("Chatbot:I am just a simple bot and don't understand that yet.")    


