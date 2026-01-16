from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from common.config import load_config
from dotenv import load_dotenv
import os

loaded = load_dotenv()
if not loaded:
    raise Exception('create a .env file with GEMINI_API_KEY var')

config = load_config(config_path='../config.json')
model = config.get('gemini',{}).get('model','')
temperature = config.get('gemini',{}).get('temperature',0.1)
max_tokens = config.get('gemini',{}).get('max_tokens',1024)
print(f'initializing model {model} with temperature {temperature} and max_tokens {max_tokens} ...')

model = ChatGoogleGenerativeAI(
    model=model,
    temperature=temperature,
    max_tokens=max_tokens
)

print('creating PromptTemplate ...')
prompt = ChatPromptTemplate.from_template("Tell me a short joke about {topic}")

print('creating output parser ...')
output_parser = StrOutputParser()

print('creating chain (prompt > model > parser) ...')
chain = prompt | model | output_parser

response = chain.invoke({"topic": "cats"})
print(response)