import os
import random
import requests
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

def get_dog_image_url():    
    url = 'https://random.dog/woof.json'
    res = requests.get(url)
    data = res.json()
    return data['url']

bot = commands.Bot(command_prefix='/', intents=intents)

@bot.event
async def on_ready():
    print(f'Estamos logados como {bot.user}')

@bot.event
async def on_ready():
    await(f'Olá, sou {bot.user}, e esses são os meus comandos: /hello, /heh, /joined, /add, /repeat, /meme, /dog, /reciclar, /poluicao e /lixo. Teste cada um deles para ver o que acontece.')
    
@bot.command()
async def hello(ctx):
    await ctx.send(f'Olá! eu sou um bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def joined(ctx, member: discord.Member):
    """Says when a member joined."""
    await ctx.send(f'{member.name} joined {discord.utils.format_dt(member.joined_at)}')

@bot.command()
async def add(ctx, left: int, right: int):
    """Adds two numbers together."""
    await ctx.send(left + right)

@bot.command()
async def repeat(ctx, times: int, content='repeating...'):
    """Repeats a message multiple times."""
    for i in range(times):
        await ctx.send(content)

@bot.command()
async def meme(ctx):
    lista = os.listdir('images')

    img_name = random.choice(lista)

    with open(f'images/{img_name}', 'rb') as f:
        #Vamos armazenar o arquivo convertido da biblioteca do Discord nesta variável!
        picture = discord.File(f)
    # Podemos então enviar esse arquivo como um parâmetro
    await ctx.send(file=picture)

@bot.command()
async def dog(ctx):
    '''Uma vez que chamamos o comando dog, o programa chama a função get_dog_image_url '''
    image_url = get_dog_image_url()
    await ctx.send(image_url)

@bot.command()
async def reciclar(ctx):
    await ctx.send("Ideias: Garrafa Pet = Vaso Para Plantas, Pneu = Banco, Caixa De Papelão = Brinquedos Grandes Como Avião, Carro...")

@bot.command()
async def poluicao(ctx):
    await ctx.send("Coisas Que Poluem Seriamente A Natureza: Motor, Combustível, Plástico, Lixo Em Terra E Rio...")

@bot.command()
async def lixo(ctx):
    await ctx.send("Lixo Que Passa Despercebido: Jogar Lixo No Chão Durante Uma Festa, Excesso de plástico comprado...")
