from google.cloud import firestore
from langchain_google_firestore import FirestoreChatMessageHistory
from langchain_openai import ChatOpenAI
from langchain_core.messages import AIMessage, HumanMessage

import config

# Setup Firebase Firestore
PROJECT_ID = "chat-history-4cc0b"
# This could be a username or a unique ID
SESSION_ID = "user_session_new"
COLLECTION_NAME = "chat_history"

# Initialize Firestore Client
print("Initializing Firestore Client...")
client = firestore.Client(project=PROJECT_ID)

# Initialize Firestore Chat Message History
print("Initializing Firestore Chat Message History")
chat_history = FirestoreChatMessageHistory(
  session_id=SESSION_ID,
  collection=COLLECTION_NAME,
  client=client
)
print("Chat History initialized.")
print("Current Chat History:", chat_history.messages)

model = ChatOpenAI(
  model=config.MODEL_NAME,
  base_url=config.BASE_URL,
  api_key=config.API_KEY,
  temperature=0
)

print("Start chatting with the AI. Type 'exit' to quit.")

while True:
  human_input = input("User: ")
  if human_input.lower() == "exit":
    break

  chat_history.add_user_message(HumanMessage(human_input))

  ai_response = model.invoke(chat_history.messages)
  chat_history.add_ai_message(AIMessage(ai_response.content))

  print(f"AI: {ai_response.content}")