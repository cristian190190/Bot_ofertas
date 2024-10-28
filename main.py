# Importa el bot desde comandos.py
from datos.integration import verificar_oferta, generar_grafico
from presentacion.comandos import bot, tarea_programada


generar_grafico("blasphemous")

"""
@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')
    # Sincroniza comandos slash con Discord al iniciar
    
    #tarea_programada.start()
    
    print("Tarea de notificación de ofertas iniciada.")
    await bot.tree.sync()
    print("Comandos slash sincronizados.")
    
if __name__ == '__main__':
    from bot_secrets import TOKEN  
    bot.run(TOKEN)

"""
