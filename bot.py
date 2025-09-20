from discord.ext import commands
import io
import aiohttp
import dotenv
import os
import discord

dotenv.load_dotenv()

bot = commands.Bot(command_prefix="!", intents=discord.Intents.all())

@bot.event
async def on_ready():
    await bot.load_extension('raw')

@bot.command(name="change_profile")
@commands.is_owner()
async def change_profile(ctx: commands.Context, url: str):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            io_ = io.BytesIO(await resp.read())

            raw = bot.raw(bot=bot)
            avatar = await raw.image_to_data_uri(io_=io_)
            await raw.modify_current_member(str(ctx.guild.id), avatarUri=avatar)
            io_.close()
            await ctx.message.add_reaction("✅")

bot.run(os.environ.get('TOKEN'))