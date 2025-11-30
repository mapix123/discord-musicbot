import discord
import asyncio
from discord.ext import commands
import os
from dotenv import load_dotenv

load_dotenv()




def get_prefix(bot, message):
    prefixes = ['!','?']
    return commands.when_mentioned_or(*prefixes)(bot, message)
bot=commands.Bot(command_prefix=get_prefix,description="A simple Discord bot")








exts=['music'] # Add the COG extensions here 


@bot.event
async def on_ready():
    song_name='Killswitch Lullaby - Flawed Mangoes' # Example song name
    activity_type=discord.ActivityType.listening # Set activity type to listening
    await bot.change_presence(activity=discord.Activity(type=activity_type, name=song_name))
    print(bot.user.name) 






    for i in exts:
        bot.load_extension(i)


bot.run(os.getenv('DISCORD_TOKEN')) # Add your discord doken here