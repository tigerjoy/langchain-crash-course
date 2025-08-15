from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

import config

messages = [
  SystemMessage(content="Solve the following math problems"),
  HumanMessage(content="What is the square root of 49?")
]

# LangChain OpenAI Chat Model Example

# Create a ChatOpenAI mode
model = ChatOpenAI(
  model=config.MODEL_NAME,
  base_url=config.BASE_URL,
  api_key=config.API_KEY,
  temperature=0
)

# Invoke the model with messages
result = model.invoke(messages)
print(f"Answer from OpenAI: {result.content}")

# Anthropic Chat Model Example

# Create a Anthropic model
model = ChatAnthropic(
  model="claude-3-5-sonnet-20240620" # type: ignore
) # type: ignore

# Invoke the model with messages
# result = model.invoke(messages)
# print(f"Answer from Anthropic: {result.content}")

# Google Chat Model Example

model = ChatGoogleGenerativeAI(
  model='gemini-2.0-flash',               
  google_api_key=config.GEMINI_API_KEY
)

# Invoke the model with messages
result = model.invoke(messages)
print(f"Answer from Gemini: {result.content}")