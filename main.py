# import asyncio
# import logging
# import os
# import shutil
# import tempfile
# from aiogram import Bot, Dispatcher, types
# from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
# from aiogram.filters import CommandStart, Command
# from yt_dlp import YoutubeDL
# import subprocess
# from dotenv import load_dotenv
# import uuid

# load_dotenv()

# API_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

# logging.basicConfig(level=logging.INFO)

# bot = Bot(token=API_TOKEN)
# dp = Dispatcher()
# bot.temp_paths = {}

# SUPPORTED_DOMAINS = ["youtube.com", "youtu.be", "instagram.com", "www.instagram.com"]

# BEST_OPTS = {
#     'format': 'bestvideo+bestaudio/best',
#     'noplaylist': True,
#     'merge_output_format': 'mp4',
#     'quiet': True
# }

# SAFE_OPTS = {
#     'format': 'bestvideo[height<=480]+bestaudio/best[height<=480]/best',
#     'noplaylist': True,
#     'merge_output_format': 'mp4',
#     'quiet': True
# }

# def is_supported_url(url: str) -> bool:
#     return any(domain in url for domain in SUPPORTED_DOMAINS)

# def get_temp_dir():
#     return tempfile.mkdtemp()

# def cleanup_temp_dir(path):
#     shutil.rmtree(path, ignore_errors=True)

# def download_video(url: str, download_path: str, ydl_opts: dict):
#     ydl_opts['outtmpl'] = os.path.join(download_path, '%(title)s.%(ext)s')
#     with YoutubeDL(ydl_opts) as ydl:
#         info = ydl.extract_info(url, download=True)
#         return ydl.prepare_filename(info)

# def extract_audio(video_path: str, output_path: str) -> str:
#     audio_path = os.path.splitext(output_path)[0] + ".mp3"
#     result = subprocess.run(
#         ["ffmpeg", "-i", video_path, "-vn", "-b:a", "192k", audio_path],
#         stdout=subprocess.PIPE,
#         stderr=subprocess.PIPE
#     )
#     if result.returncode != 0:
#         raise RuntimeError(result.stderr.decode())
#     return audio_path

# @dp.message(CommandStart())
# async def cmd_start(message: types.Message):
#     await message.answer("Welcome! Send me a YouTube or Instagram video link to download it.")

# @dp.message(Command("help"))
# async def cmd_help(message: types.Message):
#     await message.answer("Send a public YouTube or Instagram video link, and I will send you the video. After that, you can request the audio (MP3). Max size: 2GB.")

# @dp.message()
# async def handle_link(message: types.Message):
#     url = message.text.strip()
#     if not is_supported_url(url):
#         await message.reply("❌ Unsupported or invalid link. Please send a public YouTube or Instagram video URL.")
#         return

#     temp_dir = get_temp_dir()
#     try:
#         await message.reply("⬇️ Downloading video (high quality)...")
#         video_path = await asyncio.to_thread(download_video, url, temp_dir, BEST_OPTS)
#         file_size = os.path.getsize(video_path)

#         if file_size <= 49 * 1024 * 1024:
#             await message.reply("📤 Sending high-quality video...")
#             await bot.send_video(message.chat.id, types.FSInputFile(video_path))
#         else:
#             await message.reply("⚠️ Too large. Retrying with lower quality...")
#             cleanup_temp_dir(temp_dir)
#             temp_dir = get_temp_dir()
#             video_path = await asyncio.to_thread(download_video, url, temp_dir, SAFE_OPTS)
#             file_size = os.path.getsize(video_path)

#             if file_size <= 49 * 1024 * 1024:
#                 await message.reply("📤 Sending optimized video...")
#                 await bot.send_video(message.chat.id, types.FSInputFile(video_path))
#             elif file_size <= 2 * 1024 * 1024 * 1024:
#                 await message.reply("📦 Video too big for preview, sending as file...")
#                 await bot.send_document(message.chat.id, types.FSInputFile(video_path))
#             else:
#                 raise ValueError("Even optimized video exceeds 2GB Telegram limit.")

#         callback_id = str(uuid.uuid4())
#         bot.temp_paths[callback_id] = video_path

#         kb = InlineKeyboardMarkup(inline_keyboard=[
#             [
#                 InlineKeyboardButton(text="🎵 Yes, send audio", callback_data=f"audio|{callback_id}"),
#                 InlineKeyboardButton(text="❌ No", callback_data="no_audio")
#             ]
#         ])
#         await message.reply("Do you want to receive the audio as MP3?", reply_markup=kb)

#     except Exception as e:
#         await message.reply(f"⚠️ Error: {e}")
#         cleanup_temp_dir(temp_dir)

# @dp.callback_query()
# async def handle_callback(callback: types.CallbackQuery):
#     if callback.data == "no_audio":
#         await callback.message.edit_text("Okay, no audio will be sent.")
#         return

#     if callback.data.startswith("audio|"):
#         callback_id = callback.data.split("|", 1)[1]
#         video_path = bot.temp_paths.get(callback_id)
#         if not video_path:
#             await callback.message.edit_text("⚠️ Session expired or invalid.")
#             return

#         temp_dir = os.path.dirname(video_path)
#         try:
#             await callback.message.edit_text("🎧 Extracting audio...")
#             audio_path = await asyncio.to_thread(extract_audio, video_path, video_path)
#             await bot.send_audio(callback.message.chat.id, types.FSInputFile(audio_path))
#             await callback.message.edit_text("✅ Done!")
#         except Exception as e:
#             await callback.message.edit_text(f"⚠️ Error extracting audio: {e}")
#         finally:
#             cleanup_temp_dir(temp_dir)
#             bot.temp_paths.pop(callback_id, None)

# if __name__ == "__main__":
#     async def main():
#         await dp.start_polling(bot)

#     asyncio.run(main())




#version 2
import asyncio
import logging
import os
import shutil
import tempfile
from aiogram import Bot, Dispatcher, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import CommandStart, Command
from yt_dlp import YoutubeDL
import subprocess
from dotenv import load_dotenv
import uuid

load_dotenv()

API_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=API_TOKEN)
dp = Dispatcher()
bot.temp_paths = {}

SUPPORTED_DOMAINS = ["youtube.com", "youtu.be", "instagram.com", "www.instagram.com"]

BEST_OPTS = {
    'format': 'bestvideo+bestaudio/best',
    'noplaylist': True,
    'merge_output_format': 'mp4',
    'quiet': True
}

SAFE_OPTS = {
    'format': 'bestvideo[height<=480]+bestaudio/best[height<=480]/best',
    'noplaylist': True,
    'merge_output_format': 'mp4',
    'quiet': True
}

COOKIE_PATH = os.path.join(os.getcwd(), 'ig_cookies.txt')

def is_supported_url(url: str) -> bool:
    return any(domain in url for domain in SUPPORTED_DOMAINS)

def get_temp_dir():
    return tempfile.mkdtemp()

def cleanup_temp_dir(path):
    shutil.rmtree(path, ignore_errors=True)

def download_video(url: str, download_path: str, ydl_opts: dict, size_limit: int = 49 * 1024 * 1024):
    ydl_opts['outtmpl'] = os.path.join(download_path, '%(title)s.%(ext)s')

    if "instagram.com" in url:
        ydl_opts['cookiefile'] = COOKIE_PATH

    with YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)

        if 'requested_downloads' in info:
            downloads = info['requested_downloads']
        else:
            downloads = [info]

        sizes_known = all(f.get('filesize') for f in downloads)
        total_size = sum(f.get('filesize', 0) or 0 for f in downloads)

        if sizes_known and total_size > size_limit:
            raise ValueError(f"Video is too large (predicted {total_size / 1024 / 1024:.2f} MB)")

        info = ydl.extract_info(url, download=True)
        return ydl.prepare_filename(info)

def extract_audio(video_path: str, output_path: str) -> str:
    audio_path = os.path.splitext(output_path)[0] + ".mp3"
    result = subprocess.run(
        ["ffmpeg", "-i", video_path, "-vn", "-b:a", "192k", audio_path],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    if result.returncode != 0:
        raise RuntimeError(result.stderr.decode())
    return audio_path

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer("Welcome! Send me a YouTube or Instagram video link to download it.")

@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer("Send a public YouTube or Instagram video link, and I will send you the video. After that, you can request the audio (MP3). Max size: 2GB.")

@dp.message()
async def handle_link(message: types.Message):
    url = message.text.strip()
    if not is_supported_url(url):
        await message.reply("❌ Unsupported or invalid link. Please send a public YouTube or Instagram video URL.")
        return

    temp_dir = get_temp_dir()
    try:
        await message.reply("⬇️ Downloading video (high quality)...")
        try:
            video_path = await asyncio.to_thread(download_video, url, temp_dir, BEST_OPTS)
        except ValueError as e:
            await message.reply(f"⚠️ {e} Trying lower quality...")
            cleanup_temp_dir(temp_dir)
            temp_dir = get_temp_dir()
            video_path = await asyncio.to_thread(download_video, url, temp_dir, SAFE_OPTS)

        file_size = os.path.getsize(video_path)

        if file_size <= 49 * 1024 * 1024:
            await message.reply("📤 Sending video...")
            await bot.send_video(message.chat.id, types.FSInputFile(video_path))
        elif file_size <= 2 * 1024 * 1024 * 1024:
            await message.reply("📦 Video too big for preview, sending as file...")
            await bot.send_document(message.chat.id, types.FSInputFile(video_path))
        else:
            raise ValueError("Even optimized video exceeds 2GB Telegram limit.")

        callback_id = str(uuid.uuid4())
        bot.temp_paths[callback_id] = video_path

        kb = InlineKeyboardMarkup(inline_keyboard=[
            [
                InlineKeyboardButton(text="🎵 Yes, send audio", callback_data=f"audio|{callback_id}"),
                InlineKeyboardButton(text="❌ No", callback_data="no_audio")
            ]
        ])
        await message.reply("Do you want to receive the audio as MP3?", reply_markup=kb)

    except Exception as e:
        await message.reply(f"⚠️ Error: {e}")
        cleanup_temp_dir(temp_dir)

@dp.callback_query()
async def handle_callback(callback: types.CallbackQuery):
    if callback.data == "no_audio":
        await callback.message.edit_text("Okay, no audio will be sent.")
        return

    if callback.data.startswith("audio|"):
        callback_id = callback.data.split("|", 1)[1]
        video_path = bot.temp_paths.get(callback_id)
        if not video_path:
            await callback.message.edit_text("⚠️ Session expired or invalid.")
            return

        temp_dir = os.path.dirname(video_path)
        try:
            await callback.message.edit_text("🎧 Extracting audio...")
            audio_path = await asyncio.to_thread(extract_audio, video_path, video_path)
            await bot.send_audio(callback.message.chat.id, types.FSInputFile(audio_path))
            await callback.message.edit_text("✅ Done!")
        except Exception as e:
            await callback.message.edit_text(f"⚠️ Error extracting audio: {e}")
        finally:
            cleanup_temp_dir(temp_dir)
            bot.temp_paths.pop(callback_id, None)

if __name__ == "__main__":
    async def main():
        await dp.start_polling(bot)

    asyncio.run(main())