import discord
from discord import app_commands, File
from discord.ext import commands, tasks
from datetime import datetime, timedelta
import asyncio
from datetime import datetime
from decimal import Decimal
import re
from integracion.Souls.main import scrap
from datos.conexion_db import Conect
from datos.integration import verificar_oferta, generar_grafico

intents = discord.Intents.default()
intents.message_content = True

input_channels = {}

data = Conect()


class BotClient(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix='/', intents=intents,
                         help_command=None, case_insensitive=True)
        self.synced = False  # Para evitar sincronizaciones múltiples

    async def setup_hook(self):
        # Llama setup_hook para configurar comandos slash
        if not self.synced:
            await self.tree.sync()
            self.synced = True


bot = BotClient()


async def channel_check(interaction: discord.Interaction):

    if interaction.channel.name != "canalofertas":
        await interaction.response.send_message("Este bot solo responde en el canal 'canalofertas'.", ephemeral=True)
        return False
    return True


@bot.event
async def on_guild_join(guild):
    embed = discord.Embed(
        title="¡Gracias por agregar el Bot!",
        description="Para empezar a usar los comandos del bot, por favor crea un canal llamado **canalofertas**.\n"
                    "Este bot solo responderá en ese canal.",
        color=discord.Color.blue()
    )
    embed.set_footer(text="¡Disfruta las ofertas!")

    for channel in guild.text_channels:
        if channel.permissions_for(guild.me).send_messages:
            await channel.send(embed=embed)
            break

# help 


@bot.tree.command(name="help")
@app_commands.check(channel_check)
async def help_command(interaction: discord.Interaction):

    embed = discord.Embed(title="Comandos del Bot",
                          description="Aquí están los comandos disponibles:", color=discord.Color.green())
    embed.add_field(
        name="add_game", value="Añade un juego a la lista de seguimiento.", inline=False)
    embed.add_field(name="delete_game",
                    value="Elimina un juego de la lista de seguimiento.", inline=False)
    embed.add_field(
        name="show_list", value="Muestra la lista de juegos en seguimiento.", inline=False)
    embed.add_field(
        name="graphic", value="Genera un gráfico con el precio histórico de un juego.", inline=False)
    await interaction.response.send_message(embed=embed)

#add_game
@bot.tree.command(name="add_game")
@app_commands.check(channel_check)
async def add_game(interaction: discord.Interaction, game_name: str):
    await interaction.response.defer()

    juego = await asyncio.to_thread(scrap, game_name)
    
    if len(juego) > 0:
        
        embed = discord.Embed(title="Juegos encontrados",
                              description="Seleccione el número del juego que desea agregar a la lista de seguimiento.", color=discord.Color.green())
        for i, j in enumerate(juego):
            embed.add_field(
                name=f"{i+1}. {j['juego']}", value=f"Plataforma: {j['plataforma']}\nPrecio: {j['precio']}\nPlataforma: Eneba", inline=False)
        await interaction.followup.send(embed=embed)

        def check(m):
            return m.author == interaction.user and m.channel == interaction.channel and m.content.isdigit() and 1 <= int(m.content) <= len(juego)

        try:
            msg = await bot.wait_for('message', check=check, timeout=30.0)
            selected_index = int(msg.content) - 1
            selected_game = juego[selected_index]
            # {'juego': 'dark souls 3 ', 'precio': '23.237 CLP', 'plataforma': 'steamDB', 'fecha': '2024-10-25 18:54:55'}

            # Aquí puedes agregar el juego a la lista de seguimiento
            precio_str = selected_game['precio']
            # Extrae solo los dígitos y el punto decimal
            precio_numerico = int(re.sub(r'[^\d]', '', precio_str))

            # Crear lista para la base de datos con el precio convertido a decimal
            game_data = [
                selected_game['juego'],     # Nombre del juego
                precio_numerico,            # Precio sin símbolo de moneda
                selected_game['fecha']      # Fecha
            ]
            data.add_juego_lista(interaction.guild.id, game_data)

            await interaction.followup.send(f"Juego '{selected_game['juego']}' agregado a la lista de seguimiento.")
        except asyncio.TimeoutError:
            await interaction.followup.send("No se recibió respuesta a tiempo. Por favor, intente de nuevo.")
    else:
        await interaction.followup.send("No se encontraron juegos con ese nombre.")

#list
@bot.tree.command(name="show_list")
@app_commands.check(channel_check)
async def show_list(interaction: discord.Interaction):
    # Llama a la función con el ID del servidor
    resultados = data.obtener_lista_reciente(interaction.guild.id)
    print(resultados)

    if resultados:
        embed = discord.Embed(
            title="Lista de Juegos en Seguimiento",
            description="Juegos que estás siguiendo con sus precios y fechas de actualización.",
            color=discord.Color.blue()
        )
        for nombre, precio, fecha in resultados:
            # Formatear el precio y la fecha
            precio_str = f"${precio:.2f}" if isinstance(
                precio, Decimal) else str(precio)
            fecha_str = fecha.strftime(
                '%Y-%m-%d') if isinstance(fecha, datetime) else str(fecha)

            embed.add_field(
                name=nombre,
                value=f"Precio: {precio_str}\nFecha: {fecha_str}\nPlataforma: Eneba",
                inline=False
            )
    else:
        embed = discord.Embed(
            title="Lista Vacía",
            description="No tienes juegos en seguimiento.",
            color=discord.Color.red()
        )

    await interaction.response.send_message(embed=embed)

#delete_game
@bot.tree.command(name="delete_game")
@app_commands.check(channel_check)
async def delete_game(interaction: discord.Interaction):
    await interaction.response.defer()

    # Obtiene la lista de juegos en la lista de seguimiento para el servidor
    juegos_lista = data.obtener_lista_reciente(interaction.guild.id)

    if juegos_lista:
        # Genera el mensaje de embed con la lista de juegos
        embed = discord.Embed(title="Lista de juegos en seguimiento",
                              description="Seleccione el número del juego que desea eliminar de la lista de seguimiento.",
                              color=discord.Color.red())

        for i, juego in enumerate(juegos_lista):
            embed.add_field(
                name=f"{i+1}. {juego[0]}", value=f"Precio: {juego[1]}\nFecha: {juego[2]}\nPlataforma: Eneba", inline=False)

        await interaction.followup.send(embed=embed)

        # Define una función de verificación para el mensaje del usuario
        def check(m):
            return m.author == interaction.user and m.channel == interaction.channel and m.content.isdigit() and 1 <= int(m.content) <= len(juegos_lista)

        try:
            # Espera a que el usuario elija el número del juego
            msg = await bot.wait_for('message', check=check, timeout=30.0)
            selected_index = int(msg.content) - 1
            selected_game_name = juegos_lista[selected_index][0]

            # Llama a la función de la base de datos para eliminar el juego

            data.delete_juego_lista(interaction.guild.id, selected_game_name)

            await interaction.followup.send(f"El juego '{selected_game_name}' ha sido eliminado de la lista de seguimiento.")
        except asyncio.TimeoutError:
            await interaction.followup.send("No se recibió respuesta a tiempo. Por favor, intente de nuevo.")
    else:
        await interaction.followup.send("No hay juegos en la lista de seguimiento.")

#graphic
@bot.tree.command(name="graphic")
@app_commands.check(channel_check)
async def graphic_command(interaction: discord.Interaction):
    # Obtiene la lista de juegos del servidor desde la base de datos
    juegos = data.obtener_lista_reciente(interaction.guild.id)

    if juegos:
        # Crear embed con la lista de juegos y su índice
        embed = discord.Embed(
            title="Lista de Juegos en Seguimiento",
            description="Selecciona el número del juego para generar el gráfico.",
            color=discord.Color.blue()
        )
        for idx, (nombre, precio, fecha) in enumerate(juegos, start=1):
            precio_str = f"${precio:.2f}" if isinstance(
                precio, Decimal) else str(precio)
            fecha_str = fecha.strftime(
                '%Y-%m-%d') if isinstance(fecha, datetime) else str(fecha)
            embed.add_field(
                name=f"{idx}. {nombre}",
                value=f"Precio: {precio_str} | Fecha: {fecha_str}\nPlataforma: Eneba",
                inline=False
            )

        # Enviar el mensaje de selección de juego
        await interaction.response.send_message(embed=embed)

        # Esperar la respuesta del usuario para seleccionar un juego
        try:
            response = await bot.wait_for(
                "message",
                check=lambda m: m.author == interaction.user and m.content.isdigit(),
                timeout=60
            )
            selected_index = int(response.content) - 1

            if 0 <= selected_index < len(juegos):
                # Obtener el juego seleccionado
                selected_game = juegos[selected_index]
                nombre_juego, precio, fecha = selected_game

                # Generar gráfico
                grafico_generado = generar_grafico(nombre_juego)
                print(grafico_generado)
                if not grafico_generado:
                    await interaction.followup.send("No hay suficientes datos para generar el gráfico.")
                    return


                # Crear embed con detalles del juego y adjuntar la imagen
                embed_result = discord.Embed(
                    title=f"Detalles de {nombre_juego}",
                    color=discord.Color.green()
                )
                embed_result.add_field(
                    name="Nombre", value=nombre_juego, inline=False)
                embed_result.add_field(
                    name="Precio", value=f"${precio:.2f}", inline=False)
                embed_result.add_field(
                    name="Fecha de Actualización", value=fecha.strftime('%Y-%m-%d'), inline=False)

                # Adjuntar la imagen generada
                file = File("price_evolution.png",
                            filename="price_evolution.png")
                embed_result.set_image(url="attachment://price_evolution.png")

                # Enviar el embed con la imagen adjunta
                await interaction.followup.send(embed=embed_result, file=file)
            else:
                await interaction.followup.send("Número inválido, intenta de nuevo.")
        except asyncio.TimeoutError:
            await interaction.followup.send("No respondiste a tiempo.")
    else:
        await interaction.response.send_message(
            embed=discord.Embed(
                title="Lista Vacía",
                description="No tienes juegos en seguimiento.",
                color=discord.Color.red()
            )
        )

# Configuración global para bloquear mensajes privados y otros ajustes si es necesario


@bot.check
async def globally_block_dms(ctx):
    if ctx.guild.id in input_channels:
        return ctx.channel.id == input_channels[ctx.guild.id]
    return True


@bot.tree.error
async def on_app_command_error(interaction: discord.Interaction, error: discord.app_commands.AppCommandError):
    # Ignora el error de CheckFailure cuando el comando se usa en un canal no permitido
    if isinstance(error, discord.app_commands.CheckFailure):
        # Opcional: puedes enviar un mensaje al usuario informando el error, o simplemente ignorarlo
        return
    else:
        # Muestra otros errores en la consola para facilitar la depuración
        print(f"Error en el comando '{interaction.command}': {error}")


async def notificacion_oferta(guild):
    # Busca el canal "canalofertas" en el servidor
    canal = discord.utils.get(guild.text_channels, name="canalofertas")
    print(f"Escaneando ofertas para {guild.name}...")

    # Si encuentra el canal, procede
    if canal:
        # Llama a la función verificar_oferta pasando el ID del servidor
        ofertas = await asyncio.to_thread(verificar_oferta, guild.id)

        # Si hay ofertas disponibles
        if ofertas:
            embed = discord.Embed(
                title="Juegos en Oferta 🎮",
                description="Estas son las ofertas disponibles:",
                color=discord.Color.blue()
            )
            for nombre, precio, fecha in ofertas:
                embed.add_field(
                    name=nombre,
                    value=f"Precio: {precio} | Fecha: {fecha} | Plataforma: Eneba",
                    inline=False
                )
            await canal.send(embed=embed)

        # Si no hay ofertas
        else:
            embed = discord.Embed(
                title="Juegos en Oferta 🎮",
                description="No hay ofertas disponibles en este momento.",
                color=discord.Color.red()
            )
            await canal.send(embed=embed)
    print("Notificación de ofertas completada.\n")


async def notificar_ofertas_para_servidores():
    # Itera en los servidores donde el bot está presente de forma secuencial
    for guild in bot.guilds:
        await notificacion_oferta(guild)
        # Espera de 5 segundos antes de pasar al siguiente servidor
        await asyncio.sleep(5)


@tasks.loop(seconds=600)  # Una vez a la semana (7 días 604800)
async def tarea_programada():
    await notificar_ofertas_para_servidores()
