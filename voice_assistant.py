import os
from dotenv import load_dotenv
 
# Load environment variables from .env file
load_dotenv()
AGENT_ID = os.getenv("AGENT_ID")
API_KEY = os.getenv("API_KEY")
if AGENT_ID is None or API_KEY is None:
    raise ValueError("AGENT_ID and API_KEY must be set in the .env file")

from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface

user_name = "Humaima"
schedule = "Finding out the best international scholarships for Masters Program in AI, Data Science, and related fields!"
prompt = f"You are a helpful assistant. Your interlocutor has the following schedule: {schedule}."
first_message = f"Hello {user_name}, how can I help you today?"

conversation_override = {
  "agent": {
    "prompt": {
      "prompt": prompt,
    },
    "first_message": first_message,
  },
}

def print_agent_response(response):
  print(f"Agent: {response}")

def print_interrupted_response(original, corrected):
  print(f"Agent interrupted, truncated response: {corrected}")

def print_user_transcript(transcript):
  print(f"User: {transcript}")


client = ElevenLabs(api_key=API_KEY)

conversation = Conversation(
  client,
  AGENT_ID,
  requires_auth=False,
  audio_interface=DefaultAudioInterface(),
  callback_agent_response=print_agent_response,
  callback_agent_response_correction=print_interrupted_response,
  callback_user_transcript=print_user_transcript,
)

try:
  conversation.start_session()
except Exception as e:
  print(f"Error starting conversation: {type(e).__name__}: {e}")
  print("\nTroubleshooting tips:")
  print("1. Check your internet connection")
  print("2. Verify your AGENT_ID is correct in the .env file")
  print("3. Ensure your ElevenLabs API key has the correct permissions")