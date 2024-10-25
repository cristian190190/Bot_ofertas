from presentacion.comandos import bot  # Importa el bot desde comandos.py

@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')
    # Sincroniza comandos slash con Discord al iniciar
    await bot.tree.sync()
    print("Comandos slash sincronizados.")

if __name__ == '__main__':
    from bot_secrets import TOKEN  
    bot.run(TOKEN)
