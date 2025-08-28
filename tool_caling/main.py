
import chainlit as cl
from agent.chatBot import get_agent_and_config
from agents.run import  Runner

@cl.on_chat_start
async def start():
    agent, config = get_agent_and_config()
    cl.user_session.set("agent", agent)
    cl.user_session.set("config", config)

    await cl.Message(content="Welcome to your AI assistant. Ask me anything!").send()

@cl.on_message
async def main(message: cl.Message):
    msg = cl.Message(content="Thinking...")
    await msg.send()

    agent = cl.user_session.get("agent")
    config = cl.user_session.get("config")

    history = cl.user_session.get("chat_history") or []
    history.append({"role": "user", "content": message.content})

    try:
        result = Runner.run_sync(
            starting_agent=agent,
            input=history,
            run_config=config
        )
        msg.content = result.final_output
        await msg.update()

    except Exception as e:
        msg.content = f"Error: {str(e)}"
        await msg.update()
