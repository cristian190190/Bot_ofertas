
from presentacion.comandos import *


@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')

if __name__ == '__main__':
    from bot_secrets import TOKEN  
    bot.run(TOKEN)
