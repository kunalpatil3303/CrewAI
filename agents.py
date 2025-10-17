from crewai import Agent
from tools import yt_tool
import os 
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_MODEL_NAME"] = "gpt-4"

llm  = ChatOpenAI(model=os.getenv("OPENAI_MODEL_NAME", "gpt-4"),
    temperature=0.7,
    openai_api_key=os.getenv("OPENAI_API_KEY"))

## Create a senior blog researcher agent

blog_researcher = Agent(
    role = "Blog Researcher from You tube videos",
    goal = "get the relevant video content for the topic {topic} from You tube channel",
    verbose  = True,
    memory = True,
    backstory = "This agent is expert in understanding videos in AI, Data Science, Machine Learning topics from You tube channels.",
    tools = [yt_tool],
    allow_delegation = True,
    llm = llm,
)

## create a senior blog writing agent with Youtube tools

blog_writer = Agent(
    role = "Blog Writer",
    goal = "Narrate compelling tech stories about the video {topic} from the You tube channel",
    verbose = True,
    memory = True,
    backstory = "This agent is expert in writing blogs on AI, Data Science, Machine Learning topics based on You tube videos.",
    tools = [yt_tool],
    allow_delegation = False,
    llm = llm,
)
    
