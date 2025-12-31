#project config

import google.generativeai as genai
genai.configure(api_key="AIzaSyAM9-Yuo9YHuOMavpN0Li--b4cLCpw82Yk")
apple = genai.GenerativeModel("gemini-2.5-flash")
chat = apple.start_chat(history=[])
print("Hi!!I'm Apple the chat-bot")
while True:
    user_input = input("User : ")

    if user_input.lower() == "bye":
        break
    
    response = chat.send_message(user_input)
    print("Apple :",response.text)
