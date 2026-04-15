"""A simple voice agent that works locally with a real OpenAI API key.
Full voice support: STT (Whisper) + LLM (GPT-4o-mini) + TTS (OpenAI TTS).
"""

import logging

from dotenv import load_dotenv

from livekit.agents import AgentServer, JobContext, cli
from livekit.agents.voice import Agent, AgentSession
from livekit.plugins import openai, silero

logger = logging.getLogger("simple-local-agent")
logger.setLevel(logging.INFO)

load_dotenv()


class SimpleAgent(Agent):
    def __init__(self) -> None:
        super().__init__(
            instructions=(
                "Your name is Kelly. You are a helpful, friendly voice assistant. "
                "Keep your responses concise and conversational. "
                "Do not use emojis, asterisks, markdown, or special characters."
            ),
        )

    async def on_enter(self) -> None:
        self.session.generate_reply(instructions="greet the user briefly")


server = AgentServer()


@server.rtc_session()
async def entrypoint(ctx: JobContext):
    session = AgentSession(
        stt=openai.STT(),          # OpenAI Whisper for speech-to-text
        llm=openai.LLM(model="gpt-4o-mini"),  # OpenAI GPT for chat
        tts=openai.TTS(),          # OpenAI TTS for text-to-speech
        vad=silero.VAD.load(),     # Silero VAD for voice activity detection
    )

    await session.start(
        agent=SimpleAgent(),
        room=ctx.room,
    )


if __name__ == "__main__":
    cli.run_app(server)
