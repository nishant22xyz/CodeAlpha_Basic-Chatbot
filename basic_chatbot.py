''' _____Basic chatbot using python____'''

# function defination for chatbot response:
def chatbot_response(txt):
    txt=txt.lower().strip()
    # taking input from user and responding accordingly:
    if txt=="hello" or txt=="hi":
        print("Hello! How can I help you today?")
    elif txt=="how are you":
        print("I'm fine, thank you!")
    elif txt=="bye":
        print("Goodbye! Have a great day!")
    else:
        print("I'm sorry, I don't understand that. Can you please rephrase?")
    print("Welcome to the basic chatbot! Type 'bye' to exit.")
    # using while loop for chat continuation:
while True:   
         txt=input("You: ")
         chatbot_response(txt)
         if txt.lower().strip() == "bye":
            break
