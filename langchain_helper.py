
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import LLMChain, SequentialChain
import os

load_dotenv(override=True)

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

llm = ChatGoogleGenerativeAI(
    model="gemini-4-hydrogen",
    google_api_key=GOOGLE_API_KEY,
    temperature=0.2,
)

def generate_food_name_and_poem(cuisine):

    prompt1 = PromptTemplate(
        input_variables=["cuisine"],
        template="Write a dish name of {cuisine} food in one word in Bangla."
    )

    name_chain = LLMChain(
        llm=llm,
        prompt=prompt1,
        output_key="dish"
    )

    prompt2 = PromptTemplate(
        input_variables=["dish"],
        template="Write a one-line poem about {dish} food in Bangla."
    )

    food_items_chain = LLMChain(
        llm=llm,
        prompt=prompt2,
        output_key="poem"
    )

    chain = SequentialChain(
        chains=[name_chain, food_items_chain],
        input_variables=["cuisine"],
        output_variables=["dish", "poem"],
        verbose=True
    )

    response = chain.invoke({"cuisine": cuisine})

    return response