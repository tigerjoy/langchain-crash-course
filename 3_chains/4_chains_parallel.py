from langchain.prompts import ChatPromptTemplate
from langchain.schema.runnable import RunnableLambda, RunnableParallel
from langchain.schema.output_parser import StrOutputParser
from langchain_openai import ChatOpenAI

import config

model = ChatOpenAI(
  # model = config.MODEL_NAME,
  base_url=config.BASE_URL,
  api_key=config.API_KEY,
  temperature=0
)

# Define a prompt template for movie summary
summary_template = ChatPromptTemplate.from_messages([
  ("system", "You are a movie critic."),
  ("human", "Provide a brief summary of the movie {movie_name}")
])

# Define plot analysis step
def analyze_plot(plot):
  plot_template = ChatPromptTemplate.from_messages([
    ("system", "You are movie critic."),
    ("human", "Analyse the plot: {plot}. What are its strengths and weaknesses?")
  ])

  return plot_template.format_messages(plot=plot)

# Define character analysis step
def analyze_characters(characters):
  character_template = ChatPromptTemplate.from_messages([
    ("system", "You are movie critic."),
    ("human", "Analyse the characters: {characters}. What are their strengths and weaknesses?")
  ])

  return character_template.format_messages(characters=characters)

# Combine analyses into a final verdict
def combine_verdicts(plot_analysis, character_analysis):
  return f"Plot Analysis: {plot_analysis}\nCharacter Analysis: {character_analysis}"

# Simplify branches with LCEL
plot_branch_chain = (
  RunnableLambda(lambda x: analyze_plot(x)) | model | StrOutputParser()
)

character_branch_chain = (
  RunnableLambda(lambda x: analyze_characters(x)) | model | StrOutputParser()
)

# Create the combined chain using LangChain 
# Expression Language (LCEL)
chain = (
  summary_template
    | model
    | StrOutputParser()
    | RunnableParallel(branches={
      "plot": plot_branch_chain,
      "characters": character_branch_chain
    })
    | RunnableLambda(lambda x: combine_verdicts(x["branches"]["plot"], x["branches"]["characters"])) # type: ignore
)

# Run the chain
result = chain.invoke({
  "movie_name": "Inception"
})

print(result)