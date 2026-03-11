import discord
from discord.ext import commands
import random
import logging.handlers
import sys
import os
import aiohttp
import asyncio
import datetime
import config


if not os.path.exists("logs"):
    os.makedirs("logs")
log_format = logging.Formatter(
    "[%(asctime)s] {%(filename)s:%(lineno)d} %(levelname)s - %(message)s"
)

stdout_handler = logging.StreamHandler(sys.stdout)
stdout_handler.setFormatter(log_format)
logfile_handler = logging.FileHandler("logs/bot.log", mode="w")
logfile_handler.setFormatter(log_format)
log = logging.getLogger("discord")
log.setLevel(logging.INFO)
log.addHandler(stdout_handler)
log.addHandler(logfile_handler)


bot = commands.Bot(
    command_prefix=config.prefix,
    owner_ids=set(config.bot_managers),
    intents=discord.Intents.all(),
    enable_debug_events=True,
)

def __init__(self, bot):
    self.bot = bot
    self.last_eval_result = None
    self.previous_eval_code = None
    self.last_exec_result = None
    self.previous_exec_code = None
    self.loaded_exception = ()

bot.help_command = None
bot.log = log
bot.config = config

@bot.event
async def on_ready():
    bot.app_info = await bot.application_info()

    log.info(
        f"\nLogged in as: {bot.user.name} - {bot.user.id}"
        f"\ndpy version: {discord.__version__}"
        "\n"
    )

    bot.session = aiohttp.ClientSession()
    bot.start_timestamp = int(datetime.datetime.now().timestamp())

@bot.event
async def on_command(ctx):
    log_text = (
        f"{ctx.message.author} ({ctx.message.author.id}): " f'"{ctx.message.content}" '
    )
    if ctx.guild:  # was too long for tertiary if
        log_text += (
            f'in "{ctx.channel.name}" ({ctx.channel.id}) '
            f'on "{ctx.guild.name}" ({ctx.guild.id})'
        )
    else:
        log_text += f"in DMs ({ctx.channel.id})"
    log.info(log_text)

@bot.event
async def on_message(message):
    await bot.wait_until_ready()
    if message.author.bot:
        return
    ctx = await bot.get_context(message)
    await bot.invoke(ctx)

async def main():
    async with bot:
        for cog in [
            "cogs." + f[:-3]
            for f in os.listdir("cogs/")
            if os.path.isfile("cogs/" + f) and f[-3:] == ".py"
        ]:
            try:
                await bot.load_extension(cog)
            except:
                log.exception(f"Failed to load cog {cog}.")
        await bot.start(config.token)

if __name__ == "__main__":
    asyncio.run(main())