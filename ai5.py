def chatbot():
    print("Chatbot: Hello! Welcome to Customer Support.")
    print("Type 'exit' to end the chat.\n")
    while True:
        user_input = input("You: ").lower()
        if user_input == "exit":
            print("Chatbot: Thank you! Have a great day.")
            break
        elif "hello" in user_input or "hi" in user_input:
            print("Chatbot: Hello! How can I assist you today?")
        elif "order" in user_input:
            print("Chatbot: You can check your order status using your order ID.")
        elif "status" in user_input:
            print("Chatbot: Please specify what status you want (order, delivery, etc.).")
        elif "payment" in user_input:
            print("Chatbot: Payment issues can be due to network errors. Try again.")
        elif "refund" in user_input:
            print("Chatbot: Refunds take 5-7 business days.")
        elif "delivery" in user_input:
            print("Chatbot: Delivery takes 3-5 working days.")
        else:
            print("Chatbot: I'm sorry, I didn't understand that. Can you rephrase?")
chatbot()

# import streamlit as st

# st.title("Simple Chatbot")

# user_input = st.text_input("You:")

# if st.button("Send"):
#     if user_input:
#         text = user_input.lower()

#         if "hello" in text:
#             response = "Hi there!"
#         elif "how are you" in text:
#             response = "I'm just code, but functioning perfectly."
#         elif "bye" in text:
#             response = "Goodbye!"
#         else:
#             response = "I didn't understand that."

#         st.write("Chatbot:", response)