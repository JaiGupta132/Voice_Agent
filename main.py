"""Terminal voice client: mic se baat karo, agent jawab dega."""
import os
import signal

from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface

load_dotenv()

AGENT_ID = os.environ["ELEVENLABS_AGENT_ID"]
API_KEY = os.getenv("ELEVENLABS_API_KEY") or None

client = ElevenLabs(api_key=API_KEY)

conversation = Conversation(
    client,
    AGENT_ID,
    requires_auth=bool(API_KEY),
    audio_interface=DefaultAudioInterface(),
    callback_agent_response=lambda r: print(f"Agent: {r}"),
    callback_user_transcript=lambda t: print(f"You:   {t}"),
)

signal.signal(signal.SIGINT, lambda *_: conversation.end_session())

print("Listening... Ctrl+C se band karo.")
conversation.start_session()
print("Session ended. ID:", conversation.wait_for_session_end())
