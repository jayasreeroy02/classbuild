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

PRODUCTS = {
    "laptop": {
        "price": 20000,
        "stock": 4,
    },
    "monitor": {
        "price": 5000,
        "stock": 5,
    },
    "keyboard": {
        "price": 2000,
        "stock": 3,
    },
}


@tool
def get_product_price(product: str) -> dict:
    """Get a product's current price in rupees.

    Args:
        product: Product name, such as "laptop", "monitor", or "keyboard".
    """
    product_name = product.strip().lower()
    if product_name not in PRODUCTS:
        raise ValueError(f"Unknown product: {product}")
    return {"product": product_name, "price": PRODUCTS[product_name]["price"]}


@tool
def get_product_stock(product: str) -> dict:
    """Get the currently available stock for a product.

    Args:
        product: Product name, such as "laptop", "monitor", or "keyboard".
    """
    product_name = product.strip().lower()
    if product_name not in PRODUCTS:
        raise ValueError(f"Unknown product: {product}")
    return {"product": product_name, "stock": PRODUCTS[product_name]["stock"]}

config: RunnableConfig = {"configurable": {"thread_id": "learning_class_room_8Dec26_relavant_agent_atempt1"}}

INSTRUCTIONS="""
you are retail store assistant
always use tools to obtain the prices and inventroy information
never invent product information
use arithmatic tools for calculations
check the store before confirming availability
do not claim an order has been placed"""

retail_agent = create_agent(
    f"{provider}:{model}",
    tools=[get_product_price, get_product_stock],
    system_prompt = INSTRUCTIONS,
    checkpointer = check_pointer,
)

response = retail_agent.invoke(
    {"messages": [HumanMessage(content="I want 20 laptops and 30 monitors. Are they available, and how much would they cost?")]},
    config=config,
)
print(response["messages"][-1].text)
