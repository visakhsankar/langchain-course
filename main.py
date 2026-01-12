from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain.tools import tool
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
#from tavily import TavilyClient

#tavily = TavilyClient()

#@tool
#def search(query: str) -> str:
#    """
#    Tool to search the web for information
#    Args:
#        query: The query to search for
#    Returns:
#        The information found
#    """
#    print(f"Searching for: {query}")
#    return tavily.search(query=query)


llm = ChatOpenAI(model="gpt-5")
#tools = [search]
#agent = create_agent(model=llm, tools=tools)
tools = [TavilySearch()]
agent = create_agent(model=llm, tools=tools)

def main():
    print("Hello from langchain-course!")
    result = agent.invoke({"messages": HumanMessage(content="search for 3 job postings for AI lead in New York city area")})
    print(result)


if __name__ == "__main__":
    main()
