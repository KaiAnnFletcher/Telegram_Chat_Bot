from telegram.ext import Updater, MessageHandler, Filters
import telegram
from telegram import Update
#from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
import openai
#from moviepy.editor import AudioFileClip
from moviepy import AudioFileClip

file = open('openAI_API_key.txt', mode='r')
openai.api_key = file.read()
file.close()

file = open('Telegram_API_Key.txt', mode='r')
TELEGRAM_API_TOKEN = file.read().strip()
print(f"TELEGRAM_API_TOKEN: {TELEGRAM_API_TOKEN}")
file.close()

messages = [{"role": "system", "content": "You are TelegramGPT, a helpful telegram bot that provides factual information in a polite manner."}]

def text_messages(update, context):
    messages.append({"role": "user", "content": update.message.text})
    response = openai.chat.completions.create(
        model="gpt-4o-mini",  # or "gpt-4o-mini", "gpt-4o", etc.
    messages=messages
    )
    ChatGPT_reply = response.choices[0].message.content
    update.message.reply_text(text=f"*[Bot]:* {ChatGPT_reply}", parse_mode=telegram.ParseMode.MARKDOWN)
    messages.append({"role": "assistant", "content": ChatGPT_reply})

# allows you to use the voice feature on your phone or laptop

def voice_message(update, context):
    update.message.reply_text("I've received a voice message! Please give me a second to respond.")
    voice_file = context.bot.getFile(update.message.voice.file_id)
    voice_file.download("voice_message.ogg")
    audio_clip = AudioFileClip("voice_message.ogg")
    audio_clip.write_audiofile("voice_message.mp3")
    audio_file = open("voice_message.mp3", "rb")
    transcript = openai.audio.transcriptions.create(model='whisper-1', file=audio_file)
    update.message.reply_text(text=f"*[You]:* _{transcript}_", parse_mode=telegram.ParseMode.MARKDOWN)
    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )
    ChatGPT_reply = response.choices[0].message.content
    update.message.reply_text(text=f"*[Bot]:* {ChatGPT_reply}", parse_mode=telegram.ParseMode.MARKDOWN)
    messages.append({"role": "assistant", "content": ChatGPT_reply})

updater = Updater(TELEGRAM_API_TOKEN, use_context=True)
dispatcher = updater.dispatcher
dispatcher.add_handler(MessageHandler(Filters.text & (~Filters.command),
text_messages))
dispatcher.add_handler(MessageHandler(Filters.voice, voice_message))
updater.start_polling()
updater.idle()