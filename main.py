import discord
import json
from datetime import date
from discord import app_commands
import datetime

class bot(discord.Client):
    async def on_ready(self):
        print(f'Logged in as {self.user} (ID: {self.user.id})')

    
intents = discord.intents.default()
intents.message_content = True
bot = bot(command_prefix="!", intents=intents)

@bot.tree.command(name="hello", description="Say hello to the bot")
async def hello(interaction: discord.Interaction): await interaction.response.send_message(f"Hello, {interaction.user.mention}! im YEti TRYstd bot nice to meet you :)")

@bot.tree.command(name="help", description="Get help with the bot commands")
async def help(interaction: discord.Interaction): await interaction.response.send_message("idk brother/sister im new here")

@bot.tree.command(name="quote", description="daily quote??")
async def quote(interaction: discord.Interaction): await interaction.response.send_message("Every time we get knocked down, we get our asses back up. Every time we take one step back, we turn around and take three steps forward")


@bot.tree.command(name="ping", description="ping the bot")
async def ping(interaction: discord.interactions): await interaction.response.send_message("PING")

@bot.tree.command(name="register", description="used to register your account in bot money tracker")
async def regist(interaction: discord.interactions):
    names = interaction.user.name
    cid = interaction.user.id

    with open("data.json", "r") as reg:
        data = json.load(reg)

    if cid in data:
        interaction.response.send_message("you can't double register mate")
        return
    else:
        data[str(cid)] = names  

        
        with open("data.json", "w") as wrt:
            json.dump(data, wrt, indent=4)

        
    await interaction.response.send_message(f"registered as:{cid}")

@bot.tree.command(name="money input", description="well used to add money to your account!")
@app_commands.describe(monyinsource="money source :)", hwmnymoney="how many did you get brother")
async def moneyin(interaction: discord.interactions,  monyinsource = str,     hwmnymoney: int = 0,):
    ideh = interaction.user.id    

    with open("data.json", "r") as input:
        data = json.load(input)

    if ideh not in data:
        await interaction.response.send_message("dude register first")
        return

    if hwmnymoney < 0:
        await interaction.response.semd_message("what? are you inputing wind or something")
        return

    if ideh in data:
        data[ideh]["currentmoney"] += hwmnymoney
        data[ideh]["moneyin"] += hwmnymoney
        data[ideh]["transactionhistory"]["subjects"] .append(monyinsource)
        data[ideh]["transactionhistory"]["usedin"].append("in")
        data[ideh]["transactionhistory"]["date"].append(datetime.datetime.now())

        argh = data[ideh]["currentmoney"]
        desu = data[ideh]["usedmoney"]

        with open("data.json", "w") as json:
            json.dump(data, json, indent= 3)

        await interaction.response.send_message(f"inputted data of {hwmnymoney} with source of {monyinsource} you could acces or see your money with check commands")
        await interaction.followup.send(f"currentmoney: {argh}, used money {desu}, money in {moneyin}")


@bot.tree.command(name="money", description="this is used to note your money usage")
@app_commands.describe(
    rsnmoney="what do you spent buddy",
    usedmoney="how much do you spent ey?"
)
async def calculate(interaction: discord.interactions, rsnmoney= str, usedmoney: int = 0):
    usid = interaction.user.id
    names= interaction.user.name

    with open("data.json", "r") as f:
        data = json.load(f)

    curent = data[usid]["currentmonet"]

    if curent<0:
        await interaction.responce.send_message("well with a respect and more more respect, your money is zero currently, SO GO GET A JOB BUDDY!")
        return

    if curent<usedmoney:
        current = data[usid]["currentmonet"]
        usdmoney = data[usid]["moneyused"]
        
        nowmoney = current - usedmoney
        newusedmoney = usdmoney + usedmoney
        
        data[usid]["currentmoney"] += nowmoney
        data[usid]["usedmoney"] += newusedmoney
        data[usid]["transactionhistory"]["subjects"] .append(rsnmoney)
        data[usid]["transactionhistory"]["usedin"].append("out")
        data[usid]["transactionhistory"]["date"].append(datetime.datetime.now())
        data[usid]["moneyout"] += usedmoney
        
        with open("data.json", "w") as json:
            json.dump(data, json, indent= 3)
        
        await interaction.response.send_message(f"i mean you could use someone money right??? i hope youre not in debt though because your money now is {nowmoney}")
        return

    if usedmoney<0:
        await interaction.response.send_message("another day, another people spend air from their wallet")
        return

    if usid not in data:
        await interaction.response.send_message("well i guess you new here, register first then some here again to spend some")
        return

    current = data[usid]["currentmonet"]
    usdmoney = data[usid]["moneyused"]
    
    nowmoney = current - usedmoney
    newusedmoney = usdmoney + usedmoney


    data[usid]["currentmoney"] += nowmoney
    data[usid]["usedmoney"] += newusedmoney
    data[usid]["transactionhistory"]["subjects"] .append(rsnmoney)
    data[usid]["transactionhistory"]["usedin"].append("out")
    data[usid]["transactionhistory"]["date"].append(water=datetime.datetime.now())
    data[usid]["moneyout"] += usedmoney

    with open("data.json", "w") as json:
     json.dump(data, json, indent= 3)

    await interaction.response.send_message(f"data in for new transaction {names}!, keep spending your money its chrismast time!")
    await interaction.followup.send(f"currentmoney: {nowmoney}, used money {newusedmoney}, money in {moneyin} and with the newest out of {usedmoney} with a reason of {rsnmoney}")

