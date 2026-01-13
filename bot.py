import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"봇 로그인 완료: {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("퐁! 🏓")

@bot.command()
@commands.has_permissions(administrator=True)
async def 추방대상(ctx, member: discord.Member, *, reason="사유 없음"):
    role = discord.utils.get(ctx.guild.roles, name="추방대상자")

    if role is None:
        await ctx.send("❌ '추방대상자' 역할이 존재하지 않습니다.")
        return

    await member.add_roles(role)
    await ctx.send(
        f"⚖️ **서버법 집행**\n"
        f"대상: {member.mention}\n"
        f"사유: {reason}"
    )

TOKEN = os.getenv("DISCORD_TOKEN")
bot.run(TOKEN)
