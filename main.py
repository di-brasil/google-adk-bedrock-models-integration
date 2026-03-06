import asyncio
from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

# 1. Create agent
agent = LlmAgent(
    name="test_agent",
    model=LiteLlm(model="bedrock/global.anthropic.claude-haiku-4-5-20251001-v1:0"),
    instruction="You are a helpful assistant. Keep answers short.",
)

# 2. Run it
async def main():
    session_service = InMemorySessionService()
    runner = Runner(agent=agent, app_name="test", session_service=session_service)
    session = await session_service.create_session(app_name="test", user_id="u1")

    response = runner.run(
        user_id="u1",
        session_id=session.id,
        new_message=types.Content(
            role="user",
            parts=[types.Part(text="Say hello in 3 languages")]
        ),
    )

    for event in response:
        if event.content and event.content.parts:
            print(event.content.parts[0].text)

asyncio.run(main())