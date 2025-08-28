
from agents import Agent
from tool.config.gemini import get_model_and_config
from tool.mathTool import add_numbers as add_tool

def get_agent_and_config():
    model, config = get_model_and_config()
    agent = Agent(
        name="Q/A chatbot",
        instructions=(
            "You are a helpful assistant. "
            "You can answer questions and perform calculations. "
        ),
        model=model,
        tools=[add_tool]
    )
    return agent, config
