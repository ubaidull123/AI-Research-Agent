from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv(override=True)

def openai():
    return ChatOpenAI(model='gpt-4o-mini')