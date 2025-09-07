import discord
import random 
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)


@bot.command()
async def clima(ctx):
    await ctx.send("Hoy va ser un dia soliado con muy buen clima.")

@bot.command()
async def saludo(ctx):
    await ctx.send("Hola bienvenido a discord.")
@bot.command()
async def saludo_nombre(ctx, nombre:str):
    await ctx.send("Hola , {nombre} bienvenido a mi servidor ")
    #wait ctx.send("Hola , nombre "bienvenido a mi servidor ")
    
@bot.command()
async def suma(ctx,numero1:int, numero2:int):
    await ctx.send(f"la suma de {numero1} + {numero2} es {numero1} +{numero2}")


@bot.command()
async def roll(ctx, dice: str):
    """Rolls a dice in NdN format."""
    try:
        rolls, limit = map(int, dice.split('d'))
    except Exception:
        await ctx.send('Format has to be in NdN!')
        return

    result = ', '.join(str(random.randint(1, limit)) for r in range(rolls))
    await ctx.send(result)

@bot.command()
async def repeat(ctx, times: int, content='repeating...'):
    """Repeats a message multiple times."""
    for i in range(times):
        await ctx.send(content)


bot.run("token")
