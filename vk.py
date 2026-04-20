from discord.ext import commands
import discord, asyncio
from spotipy.oauth2 import SpotifyClientCredentials
from urllib import request
def vk(bot):
    @bot.slash_command(name='play_vk', description="Воспроизведение песни из вк")
    async def play(ctx, url:str):
        if "vk.com" in url:
            if ctx.author.voice:
                voice_channel = ctx.author.voice.channel
                vc = await voice_channel.connect()
                vc.play(discord.FFmpegPCMAudio(url), after=lambda e: print(f'Ошибка воспроизведения: {e}') if e else None)
                await ctx.send(f"Воспроизвожу: {url}")
                while vc.is_playing():
                    await asyncio.sleep(1)
                await vc.disconnect()
            else:
                await ctx.send("Вы должны находиться в голосовом канале!")
        else:
            await ctx.send("Ссылка должна быть с vk.com!")