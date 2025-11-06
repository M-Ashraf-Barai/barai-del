from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain_core.tools import tool
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import MemorySaver
from ddgs import DDGS
from dotenv import load_dotenv
import os
import streamlit as st
load_dotenv()
st.markdown(
    """
    <style>
    #MainMenu {visibility: hidden;} /* Hide hamburger menu */
    header {visibility: hidden;}    /* Hide Streamlit header */
    footer {visibility: hidden;}    /* Hide default footer */

    /* Custom sticky footer */
    .custom-footer {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background-color: white;
        text-align: center;
        padding: 10px;
        font-size: 14px;
        color: gray;
        border-top: 1px solid #ddd;
        z-index: 9999;
    }
    </style>

    <div class="custom-footer">
        © 2025 Barai del – 📸 Built by <b>M-Ashraf-Barai</b>
    </div>
    """,
    unsafe_allow_html=True
)
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.5,
    max_tokens=512,
    max_retries=3,
    timeout=60.0,
    api_key=GROQ_API_KEY,
    verbose=False,
)

st.title("🧠 Agent with Memory using LangChain and Groq LLM")
st.markdown("<h1 style=color:green;>HERE YOU GO</h1>",unsafe_allow_html=True)












search_ddg = DDGS()
@tool
def search(query: str) -> str:
    """Use this tool to search the web for current information."""
    results = search_ddg.text(query, max_results=1)
    return results[0]['body'] if results else "No results found."
    # return results if results else "No results found."

@tool
def calculate_time(train_A_speed: float, train_B_speed: float, distance: float) -> float:
    """Calculate the time (in hours) for two trains moving toward each other to meet."""
    relative_speed = train_A_speed + train_B_speed
    time = distance / relative_speed
    return time

# 3- CREATE MEMORY
memory = MemorySaver()
thread_id = "user-session-1"
agent = create_agent(
    model=llm,
    tools=[search,calculate_time],
    checkpointer=memory,
)


if "messages" not in st.session_state:
    st.session_state.messages = []

if query := st.chat_input("Ask me anything:"):
    st.session_state.messages.append({"role":"user","content":query})

 
    try:
        response = agent.invoke(
        {"messages":[HumanMessage(content=query)]},
        config={"configurable": {"thread_id": thread_id},
                "recursion_limit": 50} # optional
    )
    except Exception as e:
        st.error(f"Agent error: {e}")
        response = {"messages":[{"content":"Sorry, something went wrong."}]}

    st.session_state.messages.append({"role":"ai","content":response['messages'][-1].content})
    # st.markdown(f"**Response:** {response['messages'][-1].content}")
for message in st.session_state.messages:
    if message["role"] == "user":
        with st.chat_message("user", avatar="🤵"):
            st.markdown(message['content'])
    else:
            st.markdown(f"**AI:** {message['content']}")




# """
# I:
# for message in st.session_state.messages:
#     if message["role"] == "user":
#         with st.chat_message("user", avatar="🤵"):
#             st.markdown(message['content'])
#     else:
#         st.markdown(f"**AI:** {message['content']}")

# what does "user" do in  with st.chat_message("user", avatar="🤵"): ?


# CHATGPT:
# Role	Effect
# "user"	Renders the message on the right (your message)
# "assistant" or "ai"	Renders on the left (model’s reply)
# "system"	Optional — not usually displayed to the user
# """
