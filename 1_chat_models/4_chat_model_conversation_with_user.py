from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

import config

# Create a ChatOpenAI model
model = ChatOpenAI(
  model=config.MODEL_NAME,
  base_url=config.BASE_URL,
  api_key=config.API_KEY,
  temperature=0
)

# Use a list to store messages
chat_history = []

# Set an initial system message (optional)
system_message = SystemMessage(content="You're a helpful AI assistant.")
# Add system message to chat history
chat_history.append(system_message)

# Chat loop
while True:
  query = input("You: ")
  if query.lower() == "exit":
    break

  # Add user message
  chat_history.append(HumanMessage(content=query))

  # Get AI response using history
  result = model.invoke(chat_history)
  response = result.content
  chat_history.append(AIMessage(content=response))

  print(f"AI: {response}")