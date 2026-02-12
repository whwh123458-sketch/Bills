# bot_hakai.py
import discord
from discord.ext import commands
import asyncio
import os

# Intents necesarios
intents = discord.Intents.default()
intents.message_content = True
intents.guilds = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

GIF_HAKAI = "https://tenor.com/view/beerus-stare-battle-of-gods-bog-hakai-gif-26661636"  # GIF de ejemplo

@bot.event
async def on_ready():
    print(f'Bot listo! Conectado como {bot.user}')

@bot.command()
async def hakai(ctx):
    # Verificar si el autor tiene permisos de administrador
    if not ctx.author.guild_permissions.administrator:
        await ctx.send("¡Como te atreves a darle ordenes al dios de la destrucción! 😤")
        return

    # Mensaje estilo Bills
    await ctx.send(f"**Antes de la creación viene la destrucción, HAKAI!! 💥**\n{GIF_HAKAI}")

    # Esperar 2 segundos antes de borrar el canal
    await asyncio.sleep(2)

    try:
        await ctx.channel.delete()
    except discord.Forbidden:
        await ctx.send("No tengo permisos para destruir este canal 😢")
    except Exception as e:
        await ctx.send(f"Ocurrió un error: {e}")

# Para Render, usa TOKEN como variable de entorno
TOKEN = os.environ.get("TOKEN")
bot.run(TOKEN)