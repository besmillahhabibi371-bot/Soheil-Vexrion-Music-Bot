import asyncio
import logging
import os
from collections import deque
from dataclasses import dataclass
from typing import Deque, Dict, Optional

import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")
PREFIX = os.getenv("COMMAND_PREFIX", "!")
logging.basicConfig(level=logging.INFO)
log = logging.getLogger("vexrion")
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix=PREFIX, intents=intents, help_command=None)

@dataclass
class Track:
    url: str
    title: str

queues: Dict[int, Deque[Track]] = {}
now_playing: Dict[int, Track] = {}

def get_queue(guild_id: int) -> Deque[Track]:
    return queues.setdefault(guild_id, deque())

async def play_next(ctx: commands.Context) -> None:
    guild_id = ctx.guild.id
    queue = get_queue(guild_id)
    if not queue:
        now_playing.pop(guild_id, None)
        return
    track = queue.popleft()
    now_playing[guild_id] = track
    voice = ctx.guild.voice_client
    if voice is None or not voice.is_connected():
        now_playing.pop(guild_id, None)
        return
    source = discord.FFmpegPCMAudio(track.url, before_options="-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5", options="-vn")
    def after_play(error: Optional[Exception]) -> None:
        if error:
            log.error("Playback error: %s", error)
        future = asyncio.run_coroutine_threadsafe(play_next(ctx), bot.loop)
        try:
            future.result()
        except Exception:
            log.exception("Could not start next track")
    voice.play(source, after=after_play)
    await ctx.send("▶️ در حال پخش: " + track.title)

@bot.event
async def on_ready() -> None:
    log.info("Vexrion Music Bot logged in as %s", bot.user)

@bot.command(name="join")
async def join(ctx: commands.Context) -> None:
    if not ctx.author.voice or not ctx.author.voice.channel:
        await ctx.send("اول وارد یک کانال صوتی شو.")
        return
    channel = ctx.author.voice.channel
    if ctx.voice_client:
        await ctx.voice_client.move_to(channel)
    else:
        await channel.connect()
    await ctx.send("🔊 وارد " + channel.name + " شدم.")

@bot.command(name="play")
async def play(ctx: commands.Context, *, audio_url: str) -> None:
    if not audio_url.startswith(("https://", "http://")):
        await ctx.send("لطفاً یک لینک مستقیم و مجاز فایل صوتی بده.")
        return
    if not ctx.author.voice or not ctx.author.voice.channel:
        await ctx.send("برای پخش، اول وارد کانال صوتی شو.")
        return
    if not ctx.voice_client:
        await ctx.author.voice.channel.connect()
    get_queue(ctx.guild.id).append(Track(url=audio_url, title=audio_url))
    if not ctx.voice_client.is_playing() and not ctx.voice_client.is_paused() and ctx.guild.id not in now_playing:
        await play_next(ctx)
    else:
        await ctx.send("➕ به صف اضافه شد.")

@bot.command(name="pause")
async def pause(ctx: commands.Context) -> None:
    voice = ctx.voice_client
    if voice and voice.is_playing():
        voice.pause()
        await ctx.send("⏸️ پخش متوقف شد.")
    else:
        await ctx.send("چیزی در حال پخش نیست.")

@bot.command(name="resume")
async def resume(ctx: commands.Context) -> None:
    voice = ctx.voice_client
    if voice and voice.is_paused():
        voice.resume()
        await ctx.send("▶️ پخش ادامه پیدا کرد.")
    else:
        await ctx.send("آهنگی برای ادامه دادن متوقف نشده است.")

@bot.command(name="skip")
async def skip(ctx: commands.Context) -> None:
    voice = ctx.voice_client
    if voice and (voice.is_playing() or voice.is_paused()):
        voice.stop()
        await ctx.send("⏭️ آهنگ رد شد.")
    else:
        await ctx.send("چیزی برای رد کردن نیست.")

@bot.command(name="stop")
async def stop(ctx: commands.Context) -> None:
    voice = ctx.voice_client
    get_queue(ctx.guild.id).clear()
    now_playing.pop(ctx.guild.id, None)
    if voice:
        voice.stop()
        await voice.disconnect()
    await ctx.send("⏹️ پخش متوقف و از کانال صوتی خارج شدم.")

@bot.command(name="queue", aliases=["q"])
async def show_queue(ctx: commands.Context) -> None:
    queue = get_queue(ctx.guild.id)
    current = now_playing.get(ctx.guild.id)
    lines = ["در حال پخش: " + current.title if current else "چیزی در حال پخش نیست."]
    lines.extend(str(i) + ". " + track.title for i, track in enumerate(queue, start=1))
    await ctx.send("\n".join(lines)[:1900])

@bot.command(name="leave")
async def leave(ctx: commands.Context) -> None:
    if ctx.voice_client:
        get_queue(ctx.guild.id).clear()
        now_playing.pop(ctx.guild.id, None)
        await ctx.voice_client.disconnect()
        await ctx.send("از کانال صوتی خارج شدم.")
    else:
        await ctx.send("در کانال صوتی نیستم.")

@bot.command(name="help")
async def help_command(ctx: commands.Context) -> None:
    await ctx.send("فرمان‌ها: !join | !play لینک-مستقیم-صوتی | !pause | !resume | !skip | !queue | !stop | !leave | !help")

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN is missing. Add it to your environment; never commit it.")
bot.run(TOKEN)
