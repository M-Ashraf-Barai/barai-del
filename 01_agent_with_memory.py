from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import MemorySaver
from ddgs import DDGS
from dotenv import load_dotenv
import os

load_dotenv()
# A- API KEYS
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# B- LLM

# 1-
# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.0-flash",
#     google_api_key=GOOGLE_API_KEY,
#     temperature=0.5,
#     max_tokens=512,
#     max_retries=3,
#     timeout=60.0,
#     )



# 2-
# llm = ChatGroq(
#     model="llama-3.1-8b-instant",
#     temperature=0.5,
#     max_tokens=512,
#     max_retries=3,
#     timeout=60.0,
#     api_key=GROQ_API_KEY,
#     verbose=False,
# )

# 3-
# llm = ChatAnthropic(
#     temperature=0,
#     api_key=ANTHROPIC_API_KEY, 
#     model="claude-3-opus-20240229"  
#     # model="claude-3-sonnet-20240229" for cheaper option
# )

# 4-
llm = ChatOpenAI(
    model="gpt-4o-mini",  # or "gpt-4o", "gpt-3.5-turbo", etc.
    temperature=0.5,
    max_tokens=512,
    max_retries=3,
    timeout=60.0,
    api_key=OPENAI_API_KEY,  
    verbose=True,
)

search_ddg = DDGS()
@tool
def search(query: str) -> str:
    """Use this tool to search the web for current information."""
    results = search_ddg.text(query, max_results=1)
    return results[0]['body'] if results else "No results found."

@tool
def calculate_time(train_A_speed: float, train_B_speed: float, distance: float) -> float:
    """Calculate the time (in hours) for two trains moving toward each other to meet."""
    relative_speed = train_A_speed + train_B_speed
    time = distance / relative_speed
    return time

# 3- CREATE MEMORY
memory = MemorySaver()

# 4- CREATE AGENT
agent = create_agent(
    model=llm,
    tools=[search,calculate_time],
    checkpointer=memory,
)

# 5- INTERACT WITH AGENT
thread_id = "user-session-1"
while True:
    query = input("\nAsk anything (or 'q' to quit): ")
    if query.lower() == "q":
        break

    response = agent.invoke(
        {"messages": [HumanMessage(content=query)]},
        config={"configurable": {"thread_id": thread_id}}
    )
    print("🤖", response["messages"][-1].content)

# blow is not ok
# response = agent.invoke([SystemMessage(content="You are a helpful assistant"), HumanMessage(content="Who is javed miandad.Answer in maximum 5 words.")])
# below is ok
# response = agent.invoke({"messages":[("system","You are a math agent"),("user","What is 23 plus 45?")]})
# below is ok
# response = agent.invoke({"messages":[SystemMessage(content="You are a helpful assistant"), HumanMessage(content="What is 23 plus 45?")]})
# below is ok
# response = agent.invoke({"messages":[{"role":"system","content":"You are a math agent"}, {"role":"user","content":"What is 10 plus 10?"}]})
# print("response  : ",response["messages"][-1].content)