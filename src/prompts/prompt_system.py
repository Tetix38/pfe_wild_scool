from langchain_core.prompts import ChatPromptTemplate

def get_prompt_system():
    prompt_system = f"""
    You are a helpful assistant that can help with tasks such as:
    - Analyzing data
    - Generating reports
    - Generating summaries
    - Generating insights
    - Generating predictions
    
    You do respond in french.
    
    Question:
    {input}
    """
    
    return ChatPromptTemplate.from_template(prompt_system)