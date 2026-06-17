from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
from tools.web_search import web_search
from langchain_core.messages import (SystemMessage,HumanMessage)
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0  # Setting temperature to 0 keeps the model focused and precise
)
from memory.memory_manager import retreive_memory
from memory.memory_manager import store_memory
def research_agent(state):

    query = state["query"]
    memories=retreive_memory(query)
    results=web_search(query)

    search_context = ""

    for result in results["results"]:

        search_context += f"""
        Title:
        {result['title']}

        Content:
        {result['content']}

        Source:
        {result['url']}

        -------------------
        """
    prompt = [

        SystemMessage(
            content="""
            You are a world-class technology researcher.

            Research the topic.

            Focus on:
            - latest developments
            - latest technologies tesla is focusing on
            - important technologies
            - opportunities
            """
        ),

        HumanMessage(
    content=f"""
    User Query:

    {query}

    Search Results:

    {search_context}


    Relevant Past Knowledge:
    {memories}
    """
)
    ]

    response = llm.invoke(prompt)
    store_memory(text=response.content,metadata={"query":query})
    return {

        "research": response.content

    }