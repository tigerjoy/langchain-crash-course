from langchain.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain.schema.output_parser import StrOutputParser
import config

# Create a OpenAI model
model = ChatOpenAI(
  model=config.MODEL_NAME,
  base_url=config.BASE_URL,
  api_key=config.API_KEY,
  temperature=0
)

# Define prompt templates (no need for seprate 
# Runnable chains)
prompt_template = ChatPromptTemplate.from_messages([
  ("system", "You are a facts expert who knows facts about the animal {animal}."),
  ("human", "Tell me {fact_count} facts.")
])

# Create the combined chain using LangCahin 
# Expression Language (LCEL)
chain = prompt_template | model | StrOutputParser()
# StrOutputParser() extract the content property

# Run the chain
# Whatever we pass will be available throughout the 
# chain
result = chain.invoke({
  "animal": "cats",
  "fact_count": 1
})

# Output
print(result)

# print("\n\n")

# chain = prompt_template | model

# result = chain.invoke({
#   "animal": "cat",
#   "fact_count": 2
# })

# print(result)