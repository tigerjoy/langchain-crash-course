from langchain_openai import ChatOpenAI

import config

llm = ChatOpenAI(
  model=config.MODEL_NAME,
  base_url=config.BASE_URL,
  api_key=config.API_KEY,  
  temperature=0
)

# Calls the LLM to get the response
result = llm.invoke("What is the square root of 49?")

print(result.content)