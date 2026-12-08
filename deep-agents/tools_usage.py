from langchain.agents import create_agent
from dotenv import load_dotenv
import os
from typing import Union


Number = Union[int, float]


def add(a: Number, b: Number) -> Number:
    """Adds two numbers together.

    Args:
        a: The first number.
        b: The second number.

    Returns:
        The sum of a and b.
    """
    return a + b


def sub(a: Number, b: Number) -> Number:
    """Subtracts the second number from the first number.

    Args:
        a: The number to subtract from.
        b: The number to subtract.

    Returns:
        The difference between a and b (a - b).
    """
    return a - b


def mul(a: Number, b: Number) -> Number:
    """Multiplies two numbers together.

    Args:
        a: The first factor.
        b: The second factor.

    Returns:
        The product of a and b.
    """
    return a * b


def divide(a: Number, b: Number) -> float:
    """Divides the first number by the second number.

    Args:
        a: The dividend (numerator).
        b: The divisor (denominator). Must not be zero.

    Returns:
        The quotient of a divided by b.

    Raises:
        ValueError: If b is equal to zero.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

load_dotenv()
model = os.getenv("MODEL_NAME")
provider = os.getenv("MODEL_PROVIDER")

agent = create_agent(
    f"{provider}:{model}",
    tools=[add, sub, mul, divide],
    system_prompt="You are a helpful assistant with access to tools to do basic math")

question = input("Enter your question: ")
response = agent.invoke({"messages": [{"role": "user", "content": question}]})
print(response)

