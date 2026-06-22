import discord
from discord.ext import commands
import random
import asyncio

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

CHANNEL_ID = 123456789  # حط ID الشانيل هنا

@bot.event
async def on_ready():
    print(f"البوت شغال: {bot.user}")
    bot.loop.create_task(auto_mention())

async def auto_mention():
    await bot.wait_until_ready()
    while not bot.is_closed():
        channel = bot.get_channel(CHANNEL_ID)
        if channel:
            members = [m for m in channel.guild.members if not m.bot]
            if members:
                member = random.choice(members)
                messages = [
                    "صلِّ على النبي محمد ﷺ 🌙",
                    "اللهم صلِّ وسلم على نبينا محمد ﷺ",
                    "صلى الله عليه وسلم ❤️"
                ]
                msg = random.choice(messages)
                await channel.send(f"{member.mention} {msg}")
        await asyncio.sleep(300)  # كل 5 دقائق

bot.run("MTUxODU4MjkzMzYyNjE2MzIwMQ.GdGzVe.vvN6jvgmR_kHyOh41kpk8tQciJhj2E4kjJYnbE")