from utils.chatbot import ask_question

while True:

    question = input("\nAsk Question (or 'exit'): ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    answer = ask_question(question)

    print("\nAnswer:")
    print(answer)