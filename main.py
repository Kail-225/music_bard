import discord
from discord.ext.commands import *
from spot import *
from vk import *
from boot import *
intents = discord.Intents.default()
intents.members = True
intents.message_content = True
bot = Bot(command_prefix="!", intents=intents, help_command=None)
t=token
@bot.event
async def on_ready():
    print(f"Logged in as {bot.user.name}")
    await bot.change_presence(activity=discord.Game(name="не help"))
    return
    print("Started without errors!")
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, CommandNotFound):
        await ctx.send("Команда не найдена. Пожалуйста, проверьте список команд с помощью `!help`.")
    elif isinstance(error, MissingAnyRole):
        await ctx.send(f"{ctx.author.mention}, у вас нет полномочий!")
    else:
        raise error
spotify(bot)
vk(bot)
bot.run(t)