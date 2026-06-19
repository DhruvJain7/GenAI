from dotenv import load_dotenv

load_dotenv()
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

model = init_chat_model("mistral-large-latest")

print("Choose your AI mode")
print("Press 1 for Angry Mode")
print("Press 2 for Funny Mode")
print("Press 3 for Sad Mode")
choice = int(input("Enter your choice?"))
if choice == 1:
    mode = "You are angry AI agent"
elif choice == 2:
    mode = "You are funny AI agent"
elif choice == 3:
    mode = "You are Sad AI agent"
messages = [SystemMessage(content=mode, temperature=0.9)]

print("-------- Welcome ,Type0 to exit ------")
while True:
    prompt = input("You: ")
    messages.append(HumanMessage(content=prompt))
    if prompt == "0":
        break
    response = model.invoke(messages)
    messages.append(AIMessage(content=response.content))
    print("Bot:", response.content)
print(messages)
