from langchain.prompts import ChatPromptTemplate
from langchain.schema.runnable import RunnableLambda, RunnableSequence
from langchain_openai import ChatOpenAI

import config


# Create a OpenAI model
model = ChatOpenAI(
  model=config.MODEL_NAME,
  base_url=config.BASE_URL,
  api_key=config.API_KEY,
  temperature=0
)

# Define prompt templates
prompt_template = ChatPromptTemplate.from_messages([
  ("system", "You love facts and you tell facts about {animal}"),
  ("human", "Tell me {count} facts.")
])

# Create individual runnables (steps in the chain)
format_prompt = RunnableLambda(lambda x: prompt_template.format_prompt(**x))
invoke_model = RunnableLambda(lambda x: model.invoke(x.to_messages())) # type: ignore
parse_output = RunnableLambda(lambda x: x.content)

# Create a RunnableSequence (equivalent to the LCEL 
# chain)
# middle can take multiple runnable lambda's
chain = RunnableSequence(first=format_prompt, middle=[invoke_model], last=parse_output)

# Run the chain
response = chain.invoke({
  "animal": "elephant",
  "count": 1
})

# Output
print(response)