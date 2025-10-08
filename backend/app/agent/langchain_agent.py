import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import AgentExecutor, create_tool_calling_agent
from stock_tool import FetchStockDataTool


API_KEY = os.getenv("API_KEY")
if not API_KEY:
    raise ValueError("API_KEY is not set. Please set it in your environment or .env file.")

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=API_KEY)

stock_tool = FetchStockDataTool()

tools = [stock_tool]

agent = create_tool_calling_agent(model, tools)
agent_executor = AgentExecutor(agent=agent, tools=tools)

agent_executor.run("Get the stock data for reliance nse for the last 3 months")

