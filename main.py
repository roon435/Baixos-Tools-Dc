import discord
from discord.ext import commands
from discord import app_commands
import os

from discord.app_commands import check, CheckFailure

TOKEN = os.getenv("DISCORD_BOT_TOKEN")

intents = discord.Intents.default()
client = commands.Bot(command_prefix="!", intents=intents)
tree = client.tree

@client.event
async def on_ready():
    await tree.sync()
    print(f"Logged in as {client.user} (ID: {client.user.id})")
    print("Slash commands synced.")

# --- Only you can use /workingdm ---
@tree.command(name="workingdm", description="DM a user a message multiple times")
@app_commands.describe(user_id="The user ID", message="Message to send", amount="How many times to send")
@check(lambda interaction: interaction.user.id == 1317632570468335698)
async def workingdm(interaction: discord.Interaction, user_id: str, message: str, amount: int):
    try:
        user = await client.fetch_user(int(user_id))
        await interaction.response.send_message(f"Sending {amount} DMs to <@{user_id}>...", ephemeral=True)
        for _ in range(amount):
            await user.send(message)
    except Exception as e:
        await interaction.followup.send(f"Error: {e}", ephemeral=True)

@workingdm.error
async def workingdm_error(interaction: discord.Interaction, error):
    if isinstance(error, CheckFailure):
        await interaction.response.send_message("You don't have permission to use this command.", ephemeral=True)

# --- Only you can use /workingecho ---
@tree.command(name="workingecho", description="Echo a message in this channel")
@app_commands.describe(message="Message to echo", amount="How many times to echo")
@check(lambda interaction: interaction.user.id == 1317632570468335698)
async def workingecho(interaction: discord.Interaction, message: str, amount: int):
    await interaction.response.send_message("Echoing...", ephemeral=True)
    for _ in range(amount):
        await interaction.channel.send(message)

@workingecho.error
async def workingecho_error(interaction: discord.Interaction, error):
    if isinstance(error, CheckFailure):
        await interaction.response.send_message("You don't have permission to use this command.", ephemeral=True)

client.run(TOKEN)
