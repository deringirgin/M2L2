import discord
from discord.ext import commands
from config import TOKEN 
import os, random
import requests

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')

@bot.command()
async def boxes(ctx):
    img_name = random.choice(os.listdir("boxes"))
    with open(f'boxes/{img_name}', 'rb') as f:
        # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        picture = discord.File(f)
   # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)




@bot.command()
async def geri_d(ctx):
    img_name = random.choice(os.listdir("images"))
    with open(f'images/{img_name}', 'rb') as f:
        # Dönüştürülen Discord kütüphane dosyasını bu değişkende saklayalım!
        picture = discord.File(f)
   # Daha sonra bu dosyayı bir parametre olarak gönderebiliriz!
    await ctx.send(file=picture)

@bot.command()
async def bilgi(ctx):
    await ctx.send(f'🔵 Mavi = Kâğıt / Karton Atık  🟡 Sarı = Plastik Atıklar  🟢 Yeşil = Cam Atıkları    ⚪ Gri = Metal Atıklar')

bot.run(TOKEN)