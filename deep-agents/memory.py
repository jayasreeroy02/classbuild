from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.runnables import RunnableConfig
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage,
    ToolMessage
)

from langchain.agents import create_agent
from langchain.tools import tool

from dotenv import load_dotenv
import os

load_dotenv()
check_pointer = InMemorySaver()
model = os.getenv("MODEL_NAME")
provider = os.getenv("MODEL_PROVIDER")
config: RunnableConfig = {"configurable": {"thread_id": "learning_class_room_8Dec26_atempt1"}}

agent = create_agent(
    f"{provider}:{model}",
    system_prompt = "You are a helpful assistant",
    checkpointer = check_pointer
)

response =agent.invoke({
    "messages": [HumanMessage(content="My name is Jayasree")]
    },
    config = config)

print("Qestion1")
print(response["messages"][-1].text)

response = agent.invoke({
    "messages": [HumanMessage(content="What is my name?")]
},
config = config)
print()
print("Qestion2")
print(response["messages"][-1].text)


#same config same checkpointer
agent2 = create_agent(
    f"{provider}:{model}",
    system_prompt = "You are a helpful assistant",
    checkpointer = check_pointer
)

response = agent2.invoke({
    "messages": [HumanMessage(content="What is my name?")]
},
config = config)

print()
print("Agent2:Qestion2")
print(response["messages"][-1].text)


#same config different  checkpointer
config2: RunnableConfig = {"configurable": {"thread_id": "learning_class_room_8Dec26_atempt2"}}

agent3 = create_agent(
    f"{provider}:{model}",
    system_prompt = "You are a helpful assistant",
    checkpointer = check_pointer
)

response = agent2.invoke({
    "messages": [HumanMessage(content="What is my name?")]
},
config = config2)

print()
print("Agent2:Qestion2")
print(response["messages"][-1].text)

for update in agent3.stream({
    "messages": [HumanMessage(content="What is the significance of stock market?)]
},
config = config2):
    print(update)