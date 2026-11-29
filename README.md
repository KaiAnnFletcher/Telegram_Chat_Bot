# Telegram Chat Bot

A Python Telegram bot that uses OpenAI to respond to text and voice messages.

## Features

- Answers text messages through the OpenAI Chat Completions API.
- Transcribes Telegram voice messages with OpenAI Whisper.
- Sends formatted responses back to Telegram.
- Keeps an in-memory conversation history while the process is running.

## Requirements

- Python 3.9 or later
- A Telegram bot token
- An OpenAI API key
- FFmpeg, required by MoviePy for audio conversion

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/KaiAnnFletcher/Telegram_Chat_Bot.git
   cd Telegram_Chat_Bot
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows:

   ```powershell
   .venv\Scripts\activate
   ```

   macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install the Python dependencies:

   ```bash
   pip install python-telegram-bot openai moviepy
   ```

4. Install FFmpeg and ensure its executable is available on your `PATH`.

## API Configuration

Create `openAI_API_key.txt` in the project root and add only the OpenAI API key:

```text
sk-your-openai-api-key
```

Create `Telegram_API_Key.txt` in the project root and add only the Telegram bot token:

```text
123456789:your-telegram-bot-token
```

Both files are read by `Telegram_Chat_Bot.py` at startup. Add them to `.gitignore` and never commit them to source control.

## Running the Bot

Start the application from the project root:

```bash
python Telegram_Chat_Bot.py
```

The bot begins polling Telegram for updates. Send it a text or voice message to begin a conversation.

## How It Works

- Text messages are appended to the in-memory `messages` list and sent to an OpenAI chat model.
- Voice messages are downloaded as `voice_message.ogg`, converted to `voice_message.mp3`, and transcribed with Whisper.
- The transcribed text is reported in Telegram, but the existing `messages` history is not updated with the transcript before the chat completion request.
- Generated text is sent back through Telegram using Markdown formatting.

## Model Configuration

The text handler currently uses `gpt-4o-mini`. The voice handler still references `gpt-3.5-turbo`, which may be unavailable on an OpenAI account. OpenAI model availability changes over time, so replace it with a currently supported model if needed:

```python
response = openai.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages
)
```

Consult the OpenAI Models documentation for models available to your account.

## Known Compatibility Notes

The script uses Telegram handlers that require imports from `telegram.ext`, but those imports are currently commented out. Ensure the script imports the classes used by the application, for example:

```python
from telegram.ext import Updater, MessageHandler, Filters
```

The `python-telegram-bot` package is available in both legacy and current API generations. When using the legacy `Updater` API, install and use a compatible pre-v20 release of `python-telegram-bot`.

## Security

- Do not commit `openAI_API_key.txt` or `Telegram_API_Key.txt`.
- Rotate a key or token immediately if it is exposed.
- Restrict the bot and API credentials appropriately.
- Restarting the process clears conversation history; the current implementation does not persist it.

## Troubleshooting

### `404 - The model has been deprecated`

Replace the retired model name in the chat completion calls with a model supported by your OpenAI account.

### The Telegram bot does not respond

Confirm that:

- `Telegram_API_Key.txt` contains a valid token.
- The Python process is running.
- The bot has been added to the chat and was started by sending `/start` if applicable.
- All required Telegram and OpenAI packages are installed.

### Voice transcription fails

Confirm that FFmpeg is installed, MoviePy can access it, and `openAI_API_key.txt` contains a key with audio transcription access.

### OpenAI authentication fails

Confirm that `openAI_API_key.txt` contains the complete key, and verify API billing and usage permissions in your OpenAI account.
