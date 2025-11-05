# I will be learning first.... while getting ideas and framing the game with CHATGPT 


#imports 
import discord
from discord.ext import commands
import logging as lg
from dotenv import load_dotenv
import os

load_dotenv()

token = os.getenv('DISCORD_TOKEN')

handler = lg.FileHandler(filename='commissioner/mybot.log',encoding='utf-8',mode='w')
# intents

intents = discord.Intents.default()
intents.message_content = True
intents.members = True


# main maal 
bot = commands.Bot(command_prefix='test ',intents=intents)

# handling a event named (on_ready) starts at bot being launched or smth
@bot.event
async def on_ready():
      print(f'Ready to go bitch {bot.user.name}')

# this event gets run when a new member joins   
@bot.event
async def on_member_join(member):
      await member.send(f'welcome mothafatha {member.name}')

#this event is run everytime a message is sent 
@bot.event
async def on_message(message):
      try:
            if message.author == bot.user:
                  await message.add_reaction('🍆')
            if 'heyo' in message.content.lower():
                  await message.delete()
                  await message.channel.send(f"{message.author.mention} what you doing.. you never say that word.. say 'heyy' instead") 
            await bot.process_commands(message)
      except Exception as exx:
            return
# purging messages
@bot.command()
async def purr(ctx,amount:int):
      deleted = await ctx.channel.purge(limit = amount+1)
      await ctx.send(f"deleted yo {amount} messages and going too", delete_after = 3)

#assigning roles
@bot.command()
async def set_role(ctx,user:discord.Member,giv_role:str):
      try:
            role = discord.utils.get(ctx.guild.roles,name = giv_role)
            if role:
                  await user.add_roles(role)
                  await ctx.send(f"{user} was assigned with the role {giv_role}!")
            else: 
                  await ctx.send(f"the role {giv_role} doesn't exist my dear {ctx.author.mention}")
      except Exception as e:
            await ctx.send(f"there was an error ig... what i saw was {e}")


#removing roles
@bot.command()
async def get_role(ctx,user:discord.Member,tak_role:str):
      try:
            role = discord.utils.get(ctx.guild.roles,name = tak_role)
            if role:
                  await user.remove_roles(role)
                  await ctx.send(f"{user} was deprived of the role {tak_role}!")
            else: 
                  await ctx.send(f"the role {tak_role} doesn't exist on the {user} my dear {ctx.author.mention}")
      except Exception as e:
            await ctx.send(f"there was an error ig... what i saw was {e}")






# bot running brr
bot.run(token, log_handler=handler, log_level=lg.DEBUG)
