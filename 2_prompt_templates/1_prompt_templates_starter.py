
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
import config

llm = ChatOpenAI(
  base_url = config.BASE_URL,
  api_key = config.API_KEY,
  model = config.MODEL_NAME,
  temperature = 0
)

# Example 1: HumanMessage with Prompt Templates

template = "Write a {tone} email to {company} expressing interest in the {position} position, mentioning {skill} as a key strength. Keep it to 4 lines max"

prompt_template = ChatPromptTemplate.from_template(template)

print(prompt_template)

# This creates a list with just 1 human message
prompt = prompt_template.invoke({
  "tone": "energetic",
  "company": "Samsung",
  "position": "AI Engineer",
  "skill": "AI"
})

# Prompt with the placeholders filled in
# It is messages
print(prompt)

result = llm.invoke(prompt)

print(result.content)

# Example 2: Prompt with System and Human Message
# (Using Tuples)
messages = [
  ("system", "You are a comedian who tells jokes about {topic}."),
  ("human", "Tell me {joke_count} jokes.")
]

prompt_template = ChatPromptTemplate.from_messages(messages)
prompt = prompt_template.invoke({
  "topic": "lawyers",
  "joke_count": 3
})
print("---- Prompt with System and Human Message --- \n\n")

print(prompt)

response = llm.invoke(prompt)

print(response.content)