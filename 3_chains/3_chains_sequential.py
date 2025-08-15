from langchain.prompts import ChatPromptTemplate
from langchain.schema.output_parser import StrOutputParser
from langchain.schema.runnable import RunnableLambda
from langchain_openai import ChatOpenAI

import config

# Create a OpenAI model
model = ChatOpenAI(
  # model = config.MODEL_NAME,
  base_url = config.BASE_URL,
  api_key = config.API_KEY,
  temperature = 0
)

# Define prompt templates
animal_facts_templates = ChatPromptTemplate.from_messages([
  ("system", "You like telling facts and you tell facts about {animal}."),
  ("human", "Tell me {count} facts.")
])

# Define a prompt template for translation to Bengali
translation_template = ChatPromptTemplate.from_messages([
  ("system", "You are a translator. Translate the following text from English (if you are unsure of the source language, please use common sense and choose English) to {language}:"),
  ("human", "{text}")
])

# Define additional processing steps using RunnableLambda
count_words = RunnableLambda(lambda x: f"Word count: {len(str(x).split())}\n{x}")
prepare_for_translation = RunnableLambda(lambda output: {"text": output, "language": "Bengali"})

# Create the combined chain using LangChain 
# Expresison Language (LCEL)
chain = animal_facts_templates | model | StrOutputParser() | prepare_for_translation | translation_template | model | StrOutputParser()

# Run the chain
result = chain.invoke({"animal": "cat", "count": 2})

# Output
print(result)