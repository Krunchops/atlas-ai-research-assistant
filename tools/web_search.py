from tavily import TavilyClient
import os
from dotenv import load_dotenv
load_dotenv()
client=TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
def web_search(
        query:str,
        max_results: int =1
):
    results=client.search(query=query, max_results=max_results,search_depth="advanced")
    return results
    