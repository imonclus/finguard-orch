from app.agent import app, root_agent
from google.adk.runners import InMemoryRunner
import asyncio

async def test():
    runner = InMemoryRunner(app=app)
    from google.genai import types
    async for event in runner.run_async(user_id="test", session_id="test_session", new_message=types.Content(role="user", parts=[types.Part.from_text(text="Analiza las transacciones de esta semana en busca de discrepancias")])):
        if event.message and event.message.content:
            print(f"[{event.author}] {event.message.content}")
        elif event.actions:
            print(f"[{event.author}] Actions: {event.actions}")

if __name__ == "__main__":
    asyncio.run(test())
