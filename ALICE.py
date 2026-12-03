import discord
from discord.ext import commands
from dotenv import load_dotenv

import logging
import os
import api_methods

def ALICE():
    #Necessary setup for discord.py
    load_dotenv()
    token = os.getenv('DISCORD_TOKEN')

    handler = logging.FileHandler(filename='./discord.log', encoding='utf-8', mode='w')
    intents = discord.Intents.default()
    intents.message_content = True
    intents.members = True

    bot = commands.Bot(command_prefix='!', intents=intents)
    role="Red"

    api_toolkit = api_methods.api_methods()

    sbr_waifu_dict = {"furina":"furina_(genshin_impact)", "hutao":"hu_tao_(genshin_impact)"}
    sbr_count_dict = {"furina":7000, "hutao":7000}


    @bot.event
    async def on_ready():
        print(f"We are ready to go in, {bot.user.name}")

    @bot.event
    async def on_member_join(member):
        await member.send(f"{bot.user.name} acknowledged {member.name} joining!")    
    

    @bot.event
    async def on_message(message):
        #Don't reply to yourself
        if message.author == bot.user:
            return
        
        if "i hate alice" in message.content.lower():
            await message.delete()
            await message.channel.send(f"{message.author.mention}, that's mean :(")

        if "mustikkapiirakka" in message.content.lower():
            await message.channel.send(f"{message.author.mention} I need to eat Mustikkapiirakka with you {message.author.display_name} PLS PLS PLS PLS!!!1!!!!!!!!!!!")
        
        await bot.process_commands(message)

    @bot.command()
    async def sako(ctx):
        await ctx.send(f"Sako makes some pretty neat rifles {ctx.author.display_name}!")

    @bot.command()
    async def red(ctx):
        role_given = discord.utils.get(ctx.guild.roles, name=role)
        if role_given:
            await ctx.author.add_roles(role_given)
            await ctx.send(f"{ctx.author.display_name} is now given {role_given}")
        else:
            await ctx.send(f"Error: Role does not exist")

    @bot.command()
    async def redRemove(ctx):
        role_given = discord.utils.get(ctx.guild.roles, name=role)
        if role_given:
            await ctx.author.remove_roles(role_given)
            await ctx.send(f"{ctx.author.display_name} is now losing {role_given}")
        else:
            await ctx.send(f"Error: Role does not exist")

    @bot.command()
    async def dm(ctx, *, msg):
        await ctx.author.send(f"You said '{msg}'")

    @bot.command()
    async def reply(ctx):
        await ctx.reply("Replying to message")

    @bot.command()
    async def badapple(ctx):
        await ctx.send(file=discord.File("./BadApple.mp4", filename="BadApple.mp4"))#, embed=embed)

    @bot.command()
    async def fox(ctx):
        """Access Randomfox API to display an image of a random fox"""
        await api_toolkit.fox_api(ctx)
        
    #Access Safebooru's API and pull a random Furina image
    @bot.command()
    async def furina(ctx):
        await api_toolkit.furina_api(ctx)

    #Access Safebooru's API and pull a random Hu Tao image
    @bot.command()
    async def hutao(ctx):
        await api_toolkit.hu_tao_api(ctx)

    @bot.command()
    async def rw(ctx, *, msg):
        """
        Access Safebooru's API for a defined tag
        Format: !rw [Waifu tag] or !rw [Waifu Alias] [Safebooru Waifu Tag]
        """
        #use dict for message handler
        #add case for new waifu names
        #TODO: add basic searching option (at least valid/invalid names)
        #TODO: save post count for dict saved waifus to remove 1 API call
        if not msg.isprintable():
            await ctx.send(f"Error: Invalid search tag")
            return

        if msg in sbr_waifu_dict and msg in sbr_count_dict:
            await api_toolkit.safebooru_request_api(ctx, tag_name=sbr_waifu_dict[msg], post_count=sbr_count_dict[msg])
            return
        
        msg_split = msg.split()
        if len(msg_split) > 2:
            await ctx.send(f"Error: Waifu search must be formatted as !rw [Waifu Alias] [Safebooru Waifu Tag]")
        elif len(msg_split) == 0:
            await ctx.send(f"Error: No Waifu to search for")
        elif len(msg.split()) == 2 and not msg_split[1].isdecimal():
            await ctx.send(f"{msg.split()[0]} not found, searching...")
            #Check Safebooru for Waifu
            post_count = await api_toolkit.safebooru_count_api(tag_name=msg_split[1])
            if post_count:
                sbr_waifu_dict.update({msg_split[0]:msg_split[1]})
                sbr_count_dict.update({msg_split[0]:post_count})
                await api_toolkit.safebooru_request_api(ctx, tag_name=sbr_waifu_dict[msg_split[0]], post_count=post_count)
                return
            else:
                await ctx.send(f"Error: {msg_split[1]} does not exist, cannot create alias for {msg_split[0]}")

        

    @bot.command()
    async def arizona(ctx):
        await api_toolkit.arizona_api(ctx)


    bot.run(token, log_handler=handler, log_level=logging.DEBUG)


if __name__ == "__main__":
    ALICE()