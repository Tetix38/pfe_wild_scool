from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from src.utils.config import get_env

DEFAULT_TEMPERATURE = 0.4

def get_llm(temperature=DEFAULT_TEMPERATURE):
    return ChatOpenAI(model="gpt-4o-mini", temperature=temperature, api_key=get_env("OPENAI_API_KEY"))

def get_local_mistral_llm(temperature=DEFAULT_TEMPERATURE):
    return ChatOllama(model="mistral", temperature=temperature)

def get_local_deepseek_llm(temperature=DEFAULT_TEMPERATURE):
    return ChatOllama(model="deepseek-r1:8B", temperature=temperature)

def get_local_openai_llm(temperature=DEFAULT_TEMPERATURE):
    return ChatOpenAI(model="gpt-oss:20B", temperature=temperature)

def get_local_openai_llm(temperature=DEFAULT_TEMPERATURE):
    return ChatOllama(model="gpt-oss:latest", temperature=temperature)