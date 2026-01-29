import discord
from discord import app_commands
import openai
import os
import json

openai.api_key = os.getenv("OPENAI_KEY")
TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
client = discord.Client(intents=intents)
tree = app_commands.CommandTree(client)

MEMORY_FILE = "memory.json"

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return {}
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)

def save_memory(data):
    with open(MEMORY_FILE, "w") as f:
        json.dump(data, f, indent=2)

@client.event
async def on_ready():
    await tree.sync()
    print(f"🤖 Bot online als {client.user}")

@tree.command(name="help", description="Toon help menu")
async def help_cmd(interaction: discord.Interaction):
    await interaction.response.send_message(
        "🤖 **AI Bot Commands**\n"
        "/ai <vraag> – Chat met AI\n"
        "/image <prompt> – Genereer afbeelding\n"
        "/help – Help menu"
    )

@tree.command(name="ai", description="Chat met AI")
async def ai(interaction: discord.Interaction, vraag: str):
    await interaction.response.defer()
    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Je bent een slimme Discord AI bot."},
            {"role": "user", "content": vraag}
        ]
    )
    await interaction.followup.send(response.choices[0].message.content)

@tree.command(name="image", description="Genereer AI afbeelding")
async def image(interaction: discord.Interaction, prompt: str):
    await interaction.response.defer()
    img = openai.Image.create(prompt=prompt, size="1024x1024")
    await interaction.followup.send(img["data"][0]["url"])

client.run(TOKEN)
