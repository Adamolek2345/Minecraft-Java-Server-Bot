from mcstatus import JavaServer
import discord
from discord.ext import commands

ip = "Your server's IP/domain"
TOKEN = "DC_Token" #Use your own
intents = discord.Intents.default()
GUILD_ID = 1234 #Use your own

mc_server = JavaServer.lookup(ip, timeout=10)
motd = "Welcome to Dolo's Bliss SMP !"

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    guild = discord.Object(id=GUILD_ID)
    bot.tree.copy_global_to(guild=guild)
    await bot.tree.sync(guild=guild)
    print("Bot is ready")


@bot.tree.command(name="status", description="Show server status")
async def status(interaction: discord.Interaction):
    await interaction.response.defer()
    server_status = await mc_server.async_status()

    message = "\n".join([
    "💎 **Server's Informations**",
    f"**MOTD:** {motd}",
    f"**Players Online:** {server_status.players.online} / {server_status.players.max}",
    f"**Version:** {server_status.version.name}",
    f"**Ping:** {round(server_status.latency)} ms",
    ])
    await interaction.followup.send(message)

bot.run(TOKEN)
