import discord
from discord.ext import commands
from model import get_class
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

# crear carpeta si no existe
if not os.path.exists("imagenes"):
    os.makedirs("imagenes")

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hi! I am a bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command() # convierte en comando ($check)
async def check(ctx): # función del comando, ctx = info del mensaje
    if ctx.message.attachments: # verifica si hay archivos (imagen)
        for attachment in ctx.message.attachments: # recorre cada archivo
            file_name= attachment.filename # nombre del archivo (ej: foto.png)
            file_url = attachment.url # link de la imagen       
            await attachment.save(f"{file_name}") # guarda la imagen en el visual
            await ctx.send(f"¡Gracias por subir la imagen! La URL de tu imagen es: {file_url}") # envía mensaje con el link
            await ctx.send(get_class(model_path="./keras_model.h5", labels_path="labels.txt", image_path=f"{file_name}")) # modelo IA, etiquetas e img
    else: # si no hay imagen
        await ctx.send("No recibí ninguna imagen. Por favor, intenta de nuevo.") # manda resultado de la IA



bot.run("")