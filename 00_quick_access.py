# A-
from langchain_ollama.llms import OllamaLLM
llm = OllamaLLM(
    model="ollama/llama3.2",
    model="llama3.2:latest",
    

    base_url="http://localhost:11434"
)
llm = OllamaLLM(model="llama3.2:latest")

# B-
from langchain_openai import ChatOpenAI
from langchain_openai import OpenAI
llm = ChatOpenAI(model_name="gpt-3.5-turbo", temperature=0)
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])


# C-
from langchain_google_genai import ChatGoogleGenerativeAI
llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.environ["GOOGLE_API_KEY"])

# D-
from langchain_anthropic import ChatAnthropic
model = ChatAnthropic(
    temperature=0,
    
    # model="claude-3-opus-20240229"  # or "claude-3-sonnet-20240229" for cheaper option
    model="claude-3-opus-20240229"  
)

# E1-
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.5,
    max_tokens=512,
    api_key=GROQ_API_KEY,
)
# E-
from langchain.agents import initialize_agent, Tool, AgentType
from langchain.memory import ConversationBufferMemory
# initialize_agent
# AgentType
# ConversationBufferMemory
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
agent = initialize_agent(
    tools=tools,
    llm=llm,
    memory=memory,
    agent=AgentType.CHAT_CONVERSATIONAL_REACT_DESCRIPTION,
    verbose=True,
    agent_kwargs={"system_message": SYSTEM_PROMPT}
)
# Tool
tools = [
    Tool(
        name="extract_application_info",
        func=extract_application_info,
        description="Use this to extract name, email, and skills from the user's message."
    ),
    # Tool(
    #     name="check_application_goal",
    #     func=check_application_goal,
    #     description="Check if name, email, and skills are provided. If not, tell the user what is missing.",
    #     return_direct=True  # ⬅️ Important!
    # )
    Tool(
    name="check_application_goal",
    func=check_application_goal,
    description="Only use this *after* you have extracted name, email, and skills using extract_application_info. It checks if anything is missing.",
    return_direct=True
)


]
response = agent.invoke({"input": user_input})
print("Bot:", response["output"])

from langgraph.prebuilt import create_react_agent
math_agent = create_react_agent(
    model=model,
    tools=[add, multiply],
    name="math_expert",
    prompt="You are a math expert. Always use one tool at a time."
)

F-


from groq import Groq
#model = "meta-llama/llama-4-maverick-17b-128e-instruct"
model="meta-llama/llama-4-scout-17b-16e-instruct"
#model = "meta-llama/llama-4-scout-17b-16e-instruct"
#model="llama-3.2-90b-vision-preview" #Deprecated
client=Groq()  
messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text", 
                    "text": query
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{encoded_image}",
                    },
                },
            ],
        }]
chat_completion=client.chat.completions.create(
        messages=messages,
        model=model
    )

print(chat_completion.choices[0].message.content)
# G-

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
output_parser = StrOutputParser()
template = ChatPromptTemplate.from_template(
        "You are a helpful assistant.\n\nUser said: {question}"
    )

chain = template | llm | output_parser

    # Generate response
response = chain.invoke({"question": prompt})

# H-

from langchain_ollama import OllamaEmbeddings
all_splits = docs
embeddings = OllamaEmbeddings(model="mxbai-embed-large")
vectorstore= FAISS.from_documents(all_splits, embeddings)

from langchain_community.embeddings import HuggingFaceEmbeddings
embeddings = HuggingFaceEmbeddings()

vector = embeddings.embed_query("hello, world!")
vectorstore = FAISS.from_documents(docs, embeddings)


# I- tools
import os
import requests

# 1- WIKIPEDIA
from langchain_community.utilities.wikipedia import WikipediaAPIWrapper
 @tool
def wiki_pedia(query: str) -> str:
    """Use this tool to get information from Wikipedia."""

    search_wikipedia = WikipediaAPIWrapper(top_k_results=1)
    result = search_wikipedia.run(query)
    return result

2-WEATHER
WEATHER_API_KEY="b7d385ad62574dc989292109251008"
@tool
def get_temperature(city: str) -> str:
    """Use this tool to get the current temperature or weather of a city."""

    API_KEY = os.environ["WEATHER_API_KEY"]
    if not API_KEY:
        raise ValueError("API key for weather service is not set in environment variables.")
 
    try:
        page = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}"
        url = requests.get(page)
        print("url : ",url)
        url.raise_for_status()
        data = url.json()
        print("data : ",data)
        return f'The current temperature in {city} is {data["current"]["temp_c"]}°C'
    except Exception as e:
        return f"An error occurred while fetching the weather data: {str(e)}"


3- NEWS
NEWS_API_KEY="9345dfe4ad234728af294dc8d9fa6422"
@tool
def news(topic: str) -> str:
    """Use this tool to get the latest news on a specific topic."""

    API_KEY = os.environ["NEWS_API_KEY"]
    if not API_KEY:
        raise ValueError("API key for news service is not set in environment variables.")
    
    try:
        page = f"https://newsapi.org/v2/everything?q={topic}&apiKey={API_KEY}"
        url = requests.get(page)
        url.raise_for_status()
        data = url.json()
        articles = data["articles"]
        if not articles:
            return f"No news articles found for the topic: {topic}"
        
        return "\n".join([f"{article['title']} - {article['source']} - {article['url']} - {article['description']}" for article in articles[:5]])
    except Exception as e:
        return f"An error occurred while fetching the news data: {str(e)}"


J-
INSTALLATION
langchain
langchain-community
langchain-ollama
langchain-google-genai
langchain-anthropic
langgraph
python-dotenv

ddgs
wikipedia



