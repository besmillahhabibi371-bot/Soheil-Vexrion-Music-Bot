# Soheil Vexrion Music Bot

A Python Discord voice bot with a queue and basic playback controls.

## Features
- Join and leave a Discord voice channel
- Play direct HTTP(S) audio-file or authorized audio-stream URLs
- Queue tracks, pause, resume, skip, stop, and view the queue
- Keeps the Discord token outside the repository

## Requirements
- Python 3.10+
- FFmpeg installed and available on PATH
- A Discord bot with Message Content Intent enabled
- A host that supports persistent processes and outbound Discord voice connections

## Run locally
1. Install FFmpeg.
2. Create a Discord bot in the Discord Developer Portal and invite it with voice permissions.
3. Copy .env.example to .env and set DISCORD_TOKEN.
4. Install dependencies: python -m pip install -r requirements.txt
5. Run: python main.py

Do not commit .env or share your bot token. If exposed, reset it in the Discord Developer Portal.

## Commands
- !join — join your voice channel
- !play <direct-audio-url> — play or queue an authorized direct audio URL
- !pause, !resume, !skip
- !queue — show the queue
- !stop — stop playback, clear queue, and disconnect
- !leave — disconnect
- !help — show commands

## Playback note
This starter accepts direct audio URLs only. It does not scrape YouTube, Spotify, or other platforms. Use sources you own or are authorized to stream.

## Hosting
GitHub stores code but does not keep the bot running. A persistent host is required for 24/7 voice operation. Free hosting and voice-network support vary; this repository does not configure a paid service.
