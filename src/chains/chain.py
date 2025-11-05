from src.prompts.prompt_system import get_prompt_system
from src.llms.llm import get_local_mistral_llm
from langchain_core.output_parsers import StrOutputParser

def get_main_chain():
    prompt_system = get_prompt_system()
    
    llm = get_local_mistral_llm()
    
    chain = prompt_system | llm | StrOutputParser()
    
    return chain