import discord
from discord.ext import commands
import requests
import secrets
from presentacion.comandos import *


@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')

if __name__ == '__main__':
    from bot_secrets import TOKEN  # Importamos el token del bot
    bot.run(TOKEN)
