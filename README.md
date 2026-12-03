# Telegram Video Bot

A Telegram bot that downloads YouTube and Instagram videos from a link and can send back the soundtrack as an MP3. Built in July 2025 with aiogram 3, yt-dlp and FFmpeg, with settings for deploying on Railway.

## How it works

1. Send the bot a YouTube or Instagram link.
2. It downloads the best quality with yt-dlp. If yt-dlp reports the file will be over 49 MB, it retries with a 480p cap.
3. Videos up to 49 MB come back as a playable video; bigger ones are sent as a file.
4. Two buttons then offer the audio, which FFmpeg extracts as a 192 kbps MP3.

Downloads run in a worker thread (`asyncio.to_thread`), so a slow download doesn't block the bot for other users.

## Run it

Needs Python 3.9+ and FFmpeg on your PATH.

```bash
pip install -r requirements.txt
cp .env.example .env   # then put your @BotFather token in TELEGRAM_BOT_TOKEN
python main.py
```

Instagram downloads need cookies from your own logged-in session: export them in Netscape format to `ig_cookies.txt` in the folder you start the bot from. The file is git-ignored; never commit it.

`Procfile` and `railway.json` hold the Railway deployment settings.

## Known limits

- Telegram's public Bot API lets bots upload at most 50 MB, so sending bigger videos as files needs a self-hosted Bot API server.
- The video waiting for an MP3 request is tracked in memory, so the audio button stops working if the bot restarts.
