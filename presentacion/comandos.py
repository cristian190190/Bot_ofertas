import discord
from discord.ext import commands
import asyncio
from integracion.Souls.main import scrap


intents = discord.Intents.default()
intents.message_content = True

input_channels = {}

bot = commands.Bot(command_prefix='/', intents=intents,
                   help_command=None, case_insensitive=True)


async def channel_check(ctx):
    if ctx.channel.name != "canalofertas":
        await ctx.send("Este bot solo responde en el canal 'canalofertas'.")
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


@bot.command()
@commands.check(channel_check)
async def help(ctx):
    embed = discord.Embed(title="Comandos del Bot",
                          description="Aquí están los comandos disponibles:", color=discord.Color.green())
    embed.add_field(
        name="/add_game", value="Añade un juego a la lista de seguimiento.", inline=False)
    embed.add_field(name="/delete_game",
                    value="Elimina un juego de la lista de seguimiento.", inline=False)
    embed.add_field(name="/show_list",
                    value="Muestra la lista de juegos en seguimiento.", inline=False)
    embed.add_field(
        name="/graphic", value="Genera un gráfico con el precio histórico de un juego.", inline=False)
    embed.add_field(
        name="/notifi", value="Configura las notificaciones de juegos en oferta.", inline=False)

    await ctx.send(embed=embed)


@bot.command()
@commands.check(channel_check)
async def ping(ctx):
    await ctx.send('Pong!')


@bot.command()
@commands.check(channel_check)
async def add_game(ctx, *args):
    juego = await asyncio.to_thread(scrap, ' '.join(args))
    if juego:
        embed = discord.Embed(title="Juegos encontrados",
                              description="Seleccione el número del juego que desea agregar a la lista de seguimiento.", color=discord.Color.green())
        for i, j in enumerate(juego):
            embed.add_field(
                name=f"{i+1}. {j['juego']}", value=f"Plataforma: {j['plataforma']}\nPrecio: {j['precio']}", inline=False)
        await ctx.send(embed=embed)

        def check(m):
            return m.author == ctx.author and m.channel == ctx.channel and m.content.isdigit() and 1 <= int(m.content) <= len(juego)

        try:
            msg = await bot.wait_for('message', check=check, timeout=30.0)
            selected_index = int(msg.content) - 1
            selected_game = juego[selected_index]
            # {'juego': 'dark souls 3 ', 'precio': '23.237 CLP', 'plataforma': 'steamDB', 'fecha': '2024-10-25 18:54:55'}
            # Aquí puedes agregar el juego a la lista de seguimiento

            await ctx.send(f"Juego '{selected_game['juego']}' agregado a la lista de seguimiento.")
        except asyncio.TimeoutError:
            await ctx.send("No se recibió respuesta a tiempo. Por favor, intente de nuevo.")
    else:
        await ctx.send("No se encontraron juegos con ese nombre.")


@bot.command()
@commands.check(channel_check)
async def show_list(ctx):
    await ctx.send('Lista de juegos en seguimiento.')


@bot.command()
@commands.check(channel_check)
async def delete_game(ctx):
    await ctx.send('Juego eliminado.')


@bot.command()
@commands.check(channel_check)
async def graphic(ctx):
    await ctx.send('Mostrando gráfico de precios.')


@bot.check
async def globally_block_dms(ctx):
    if ctx.guild.id in input_channels:
        if ctx.command.qualified_name == "help":
            return True
        return ctx.channel.id == input_channels[ctx.guild.id]
    return True


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.errors.CheckFailure):
        return
    else:
        raise error
