from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI

import config

llm = ChatOpenAI(
  model=config.MODEL_NAME,
  base_url=config.BASE_URL,
  api_key=config.API_KEY,
  temperature=0
)

# Hard coded conversation history
messages = [
  SystemMessage("You are an expert in socia media content strategy"),
  HumanMessage("Give a short tip to create engaging posts on Instagram"),
]

result = llm.invoke(messages)

print(result.content)

messages.append(AIMessage(result.content))
messages.append(HumanMessage("Thank you!"))

result = llm.invoke(messages)

print(result.content)
