from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.chat_models import init_chat_model
import os

load_dotenv()
# model = init_chat_model(
#     model = "gemini-3.1-flash-lite",
#     model_provider = "google_genai")
# pattern => provider:name
#model_name = "google_genai:gemini-3.1-flash-lite"
model_name = f"{os.getenv('MODEL_PROVIDER')}:{os.getenv('MODEL_NAME')}"
model = init_chat_model(model_name)
input_text = input("Enter your question: ")
response = model.invoke(input_text)
other_llm = init_chat_model("google_genai:gemini-3.1-flash-lite")
response = other_llm.invoke(input_text)
print(response.text)