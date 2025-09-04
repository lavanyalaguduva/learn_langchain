import os
import time
from getpass import getpass

from dotenv.main import load_dotenv

load_dotenv()
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY") or getpass("Enter LangSmith API Key: ")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_ENDPOINT"] = "https://api.smith.langchain.com"
# you can change this as preferred
os.environ["LANGCHAIN_PROJECT"] = "learn_langchain"

############################################## default tracing ##################################################
from langchain_openai import ChatOpenAI

# setting up the model
openai_model = "gpt-4o-mini"
os.environ["OPENAI_API_KEY"] = os.getenv("OPEN_API_KEY") or getpass("Enter the API Key")
default_llm = ChatOpenAI(temperature=0.0, model=openai_model)
default_llm.invoke("hello")

##############################################tracing non-langchain code ##################################################
import random
from langsmith import traceable
from tqdm.auto import tqdm


# add the @traceable decorator
@traceable
def generate_random_number():
    return random.randint(0, 100)


@traceable
def generate_string_delay(input_str: str):
    number = random.randint(1, 5)
    time.sleep(number)
    return f"{input_str} ({number})"


# modify traceable names to make it more readable in GUI
@traceable(name="Chitchat Maker")
def random_error():
    number = random.randint(0, 1)
    if number == 0:
        raise ValueError("Random error")
    else:
        return "No error"


for _ in tqdm(range(10)):
    generate_random_number()
    generate_string_delay("Hello")
    try:
        random_error()
    except ValueError:
        pass
