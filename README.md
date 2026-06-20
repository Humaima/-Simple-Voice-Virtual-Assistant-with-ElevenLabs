# 🎙️ Simple Voice Virtual Assistant with ElevenLabs

A lightweight Python voice assistant powered by **ElevenLabs Conversational AI**. The assistant listens to your voice, responds naturally, and supports custom prompts and personalized greetings.

## ✨ Features

* 🎤 Real-time voice conversations
* 🧠 Powered by ElevenLabs Conversational AI
* 🔊 Natural speech synthesis
* 👤 Personalized greetings
* ⚙️ Custom system prompts
* 🔐 Environment variable support with `.env`
* 📝 Displays user transcripts and agent responses

---

## 📂 Project Structure

```text
.
├── voice_assistant.py
├── .env
├── requirements.txt
└── README.md
```

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/simple-voice-assistant.git
cd simple-voice-assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/Mac**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install elevenlabs python-dotenv
```

---

## 🔑 Configure Environment Variables

Create a `.env` file in the project root:

```env
AGENT_ID=your_agent_id
API_KEY=your_elevenlabs_api_key
```

Replace the values with your ElevenLabs credentials.

---

## 🛠 Usage

Run the assistant:

```bash
python voice_assistant.py
```

The assistant will:

1. Start a voice session.
2. Listen to your speech.
3. Generate responses using ElevenLabs AI.
4. Speak back naturally.

---

## ⚙️ Customization

### Change User Name

```python
user_name = "Humaima"
```

### Change Assistant Context

```python
schedule = "Finding out the best international scholarships for Masters Program in AI, Data Science, and related fields!"
```

### Customize Greeting

```python
first_message = f"Hello {user_name}, how can I help you today?"
```

---

## 📦 Dependencies

* Python 3.9+
* elevenlabs
* python-dotenv

Install manually:

```bash
pip install elevenlabs python-dotenv
```

---

## Error Handling

The program includes basic troubleshooting:

* ✔ Check internet connection.
* ✔ Verify `AGENT_ID`.
* ✔ Verify API key permissions.
* ✔ Catch connection errors gracefully.

---

## Example Output

```text
User: What scholarships are available for AI Master's programs?

Agent: There are several international scholarships available for AI and Data Science master's programs. Would you like opportunities in Europe, the US, or Asia?
```

---

## Future Improvements

* 📅 Task reminders
* 🌦 Weather updates
* 📰 News summaries
* 🧠 Memory support
* 📧 Email integration
* 📆 Calendar synchronization
* 🤖 Personal productivity assistant features

---

## License

This project is licensed under the MIT License.

---

## Acknowledgements

* [ElevenLabs](https://elevenlabs.io/)
* Python
* python-dotenv

Built with ❤️ using ElevenLabs Conversational AI.
