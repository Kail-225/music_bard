import spotipy,discord
from discord.ext import commands
from asyncio import *
from boot import *
path=player_path
sp = spotipy.Spotify(auth_manager=spotipy.SpotifyClientCredentials(client_id=spotify_client_id, client_secret=spotify_client_secret))
def spotify(bot):
    @bot.slash_command(name='play_s', description="Воспроизведение песни из спотифай")
    async def play(ctx, url:str):
        track_id = url[url.rfind("/")+1:url.find("?")]
        track = sp.track(track_id)
        #print(f"Track: {track['uri']}")
        music=sp.start_playback(context_uri=track['uri'])
        print(music)
        try:
            voice_channel = ctx.author.voice.channel
            if voice_client and voice_client.is_connected():
                await voice_client.move_to(voice_channel)
            else:
                voice_client = discord.utils.get(bot.voice_channels, guild=ctx.guild,name=voice_channel)
                await voice_channel.connect()
            if voice_client.is_playing():
                await ctx.send("Уже воспроизводится другая музыка.")
            else:
                audio_source = discord.FFmpegPCMAudio(
                    executable=path,
                    source=music,
                    options="-vn"
                    )
                voice_channel.play(audio_source)
                while voice_client.is_playing() or voice_client.is_paused():
                    await sleep(1)
                await voice_client.disconnect()
        except AttributeError:
            await ctx.send("Вы должны находиться в голосовом канале для запуска команды.")
        except Exception as e:
            print(f"Произошла ошибка: {e}")
    #@bot.slash_command(name='play', description="Воспроизведение музыки")
    #async def pl(ctx, url: str):
    #    if ctx.author.voice and ctx.author.voice.channel:
    #        voice_channel = ctx.author.voice.channel
     #       voice_client = await voice_channel.connect()
      #      track_id = url[url[fid:lid]]
       #     track = sp.track(track_id)
        #    preview_url = track['preview_url']  # Получение URL предпросмотра трека
         #   if preview_url:
          #      source = discord.FFmpegPCMAudio(preview_url, **FFMPEG_OPTIONS)
           #     voice_client.play(source)
            #    await ctx.send(f'Играет: {track["name"]} by {track["artists"][0]["name"]}')
            #else:
            #    await ctx.send("К сожалению, данный трек не имеет доступного предпросмотра.")
        #else:
        #    await ctx.send("Вы должны быть в голосовом канале, чтобы использовать эту команду.")
    #@bot.slash_command(name='as', description="отображение ссылки")
    #async def gsa(ctx, furl: str):
    #    fid=furl.rfind("/")+1
    #    lid=furl.find("?")
    #    url=
    #    await ctx.send(furl[fid:lid])
    #@bot.slash_command(name='url', description="Воспроизведение музыки")
    #async def play(ctx, url:str):
    #    track_id = url[url.rfind("/")+1:url.find("?")]
    #    track = sp.track(track_id)
        #print(f"Track: {track}\n id: {track_id}")
    #    preview_url = track['external_urls']['spotify']
    #    print(preview_url)
    @bot.slash_command(name='plays', description="Воспроизведение музыки")
    async def play_s(ctx, url:str):
        track_id = url[url.rfind("/")+1:url.find("?")]
        track = sp.track(track_id)
        #print(f"Track: {track}\n id: {track_id}")
        preview_url = track['external_urls']['spotify']
        print(preview_url)
        try:
            # Асинхронный запуск команды spotDL
            process = await create_subprocess_exec("spotdl", "download", preview_url, stdout=discord.asyncio.subprocess.PIPE, stderr=discord.asyncio.subprocess.PIPE)
            stdout, stderr = await process.communicate()
            if process.returncode == 0:
                print(f"Трек успешно загружен: {stdout.decode().strip()}")
                #try:
                    #playsound(file_path)
                    #print("Аудио успешно воспроизведено!")
                #except Exception as e:
                    #print(f"Ошибка при воспроизведении: {e}")
            else:
                print(f"Ошибка при загрузке трека: {stderr.decode().strip()}")
        except Exception as e:
            print(f"Произошла ошибка: {e}")