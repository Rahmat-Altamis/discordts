import discord
import json
from datetime import date
from discord import app_commands
import datetime
from discord.ext import commands
import csv
import random
from datetime import datetime, timedelta
from openrouter import OpenRouter
import pillow

client = OpenRouter(
    api_key="YOUR_API_KEY",
    server_url="https://ai.hackclub.com/proxy/v1",
)


intents = discord.Intents.default()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

    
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
        data[str(cid)] = {
            "username":names,
            "gamblemoney":0,
            "currentmoney":0,
            "usedmoney": 0,
            "moneyin": 0,
            "moneyout": 0,
            "transactionhistory":{
                "subjects":[],
                "usedin": [],
                "date":[]
            }
        
        }

        
        with open("data.json", "w") as wrt:
            json.dump(data, wrt, indent=4)

        
    await interaction.response.send_message(f"registered as:{names} with id of {cid}")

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


    data[usid]["currentmoney"] -= nowmoney
    data[usid]["usedmoney"] += newusedmoney
    data[usid]["transactionhistory"]["subjects"] .append(rsnmoney)
    data[usid]["transactionhistory"]["usedin"].append("out")
    data[usid]["transactionhistory"]["date"].append(datetime.datetime.now())
    data[usid]["moneyout"] += usedmoney

    with open("data.json", "w") as json:
     json.dump(data, json, indent= 3)

    await interaction.response.send_message(f"data in for new transaction {names}!, keep spending your money its chrismast time!")
    await interaction.followup.send(f"currentmoney: {nowmoney}, used money {newusedmoney}, money in {moneyin} and with the newest out of {usedmoney} with a reason of {rsnmoney}")

@bot.tree.command(name="random jokes", description="use 23910 joke example from kaggle, use randint to choose one")
async def hello(interaction: discord.Interaction):

    with open('shortjokes.csv', mode='r', newline='',) as file:
        reader = csv.reader(file)
        rows = list(reader)

        number = random.randint(1, 231657)
        response = rows[number][1]

    await interaction.response.send_message(f"{response}")
    return

@bot.tree.command(name="crowd funding", description="collecting money to gamble (this is not for economics slash system)")
async def crowdfund(interaction: discord.Interaction):
    usid = interaction.user.id

    with open("data.json", "r") as f:
            data = json.load(f)

    if usid not in data:
        await interaction.response.send_message("mate, register yourself by /register")
        return

    lastpull = data[usid]["lastfund"]
    now = datetime.now()
    wait = timedelta(hours=24)-(now-lastpull)

    if (now - lastpull) < timedelta(hours=24):
        await interaction.response.send_message(f"im sorry crowd funding could only be used once per day wait for  {wait}")

    curgamble = data[usid]["gamblemoney"]
    crowdfunded = random.randint(25, 60)

    currgamblemoney = curgamble + crowdfunded

    data[usid]["gamblemoney"] = currgamblemoney
    data[usid]["lastfund"].append(datetime.datetime.now())

    with open("data.json", "w") as json:
     json.dump(data, json, indent= 3)

    await interaction.response.send_message(f"the crowd fund you {crowdfunded} your balance is now {currgamblemoney}, LETS GO GAMBLING!")



@bot.tree.command(name="gamble?? (red or blue type)", description="well obviously, gambling you have 2 choice which double or nothing!")
@app_commands.describe(type="well uhh red or blue do you chose?", gmblemoney="how much money do you want to gamble?")
async def gamble(interaction: discord.Interaction, type:str, gmblemoney:int = 0):
    usid = interaction.user.id
    name = interaction.user.name

    with open("data.json", "r") as f:
                data = json.load(f)

    curgamble = data[usid]["gamblemoney"]

    if gmblemoney<0:
        rslt = random.randint("red", "blue")
           
        await interaction.response.send_message(f"another people gamble nothing,but the result is {rslt}!")
        return
    if gmblemoney>curgamble:
        await interaction.response.send_message("im sorry we dont provide any loan here")
        return
    if type not in ["red", "blue"]:
        await interaction.response.send_message("sorry but the type you gambling is not valid please enter valid string")
        return


    results = random.randint("red", "blue")
    
    if results==type:
                so= (curgamble + gmblemoney)
    
                data[usid]["gamblemoney"]= so
                with open("data.json", "w") as json:
                     json.dump(data, json, indent= 3)
    
                await interaction.response.send_message(f"CONGRATS! {name} you win {gmblemoney*2}!!! with gamble balance of {so}")
                return
    
    
    else:
     si=(curgamble - gmblemoney)

     data[usid]["gamblemoney"]= si
     with open("data.json", "w") as json:
         json.dump(data, json, indent=3)

     await interaction.response.send_message(f"OOF you lost {gmblemoney} from your wallet try again? (your balance is {si}")

    
@bot.tree.command(name="gamble roullete", description="gamble your money in roullete wheel (1-8) with up to 8x multiplier")
@app_commands.describe(number="choose a number from 1-8", gmblerlt="how much money you wanna spend on the roullete")
async def roullete(interaction: discord.Interaction, number:int, gmblerlt:int = 0):
    usid = interaction.user.id
    name = interaction.user.name

    with open("data.json", "r") as f:
            data = json.load(f)

    crgamble = data[usid]["gamblemoney"]    

    if gmblerlt<0:
        roullete = random.randint(1, 8)
        await interaction.response.send_message(f"congrats you gamble nothing but the roullete result is {roullete}, cheap delusioner @{name}")
        return

    if gmblerlt>crgamble:
        await interaction.response.send_message("GUYS! THIS GUY WANNA ROB ME, HELP!")
        return

    if number not in range(1, 9):
        await interaction.response.send_message("umm okay but please choose a number from 1 to 8 only, you could count right?")
        return

    roulleterslt = random.randint(1, 8)

    if roulleterslt==number:
        await interaction.response.send_message(f"CONGRATS! {name} you win!")

        gambling =(crgamble - gmblerlt) + (gmblerlt * 8)
        data[usid]["gamblemoney"]= gambling

        with open("data.json", "w") as json:
                 json.dump(data, json, indent=3)

        await interaction.followup.send(f"your win {gmblerlt * 8} and with new balance of {gambling}")
        return

    else:
        await interaction.response.send_message(f"OOF you lost {gmblerlt} from your wallet try again? (your balance is {crgamble - gmblerlt})")

        gambling =(crgamble - gmblerlt)
        data[usid]["gamblemoney"]= gambling

        with open("data.json", "w") as json:
                 json.dump(data, json, indent=3)

        await interaction.followup.send(f"your lost {gmblerlt} and with new balance of {gambling} aww so sad")
        return

@bot.tree.command(name="gamble check", description="i mean you wanna gamble but dont know your financial condition right? check it")
async def chick(interaction: discord.interactions):
    usid = interaction.user.id
    name = interaction.user.name

    with open("data.json", "r") as f:
            data = json.load(f)

    if usid not in data:
        await interaction.response.send_message("mate, register yourself by /register")
        return

    gamblemoney= data["usid"]["gamblemoney"]

    if gamblemoney < 0:
        await interaction.response.send_message("well let me guess.... you either good boy that never gamble, or a worst gambler that lost all your money, anyway your balance is 0 go crowdfunding mate or maybe ask some from yout friends")
        return

    if gamblemoney < 50:
        await interaction.response.send_message(f"your balance is {gamblemoney} not bad but LETS GO GAMBLING!!!!")
        return

    if gamblemoney > 100:
        await interaction.response.send_message(f"your balance is {gamblemoney} nice brother/sister, but dont forget to gamble responsibly")
        return

    if gamblemoney < 1500:
        await interaction.response.send_message(f"MAFIA YOU ARE FOR SURE A MAFIA, your balance is {gamblemoney} YOU ARE A MAFIA")
        return

@bot.tree.command(name="AI/LLM", description="ask him maybe he could give you candy for new year")
@app_commands.describe(prompt="ask him anything")
async def ai(interaction: discord.Interaction, prompt:str):
    response = client.chat(
        model="qwen/qwen3-32b",
        messages={
             {"role": "user", "content": prompt}
        }
    )

    await interaction.response.send_message(f"{response.choices[0].message.content}")
    return

@bot.tree.command(name="wallet roast", description="what if an LLM roast your wallet?")
async def roast(interaction: discord.Interaction):
    usid = interaction.user.id
    name = interaction.user.name

    with open("data.json", "r") as f:
         data = json.load(f)

    if usid not in data:
        await interaction.response.send_message("mate, the bot cant roast your wallet when you dont even have one here, register yourself")
        return

    wallet = data["usid"]

    prompt = f"roast this wallet balance of {name} with detailed json in here: {wallet}: with a reason"

    response = client.chat.send(
    model="qwen/qwen3-32b",
    messages=[
        {"role": "user", "content": prompt}
    ],
    stream=False,
    )
    await interaction.response.send_message("goodluck mate")
    await interaction.followup.send_message(f"{response.choices[0].message.content}")

@bot.tree.command(name="wallet check", description="check your wallet balance")
async def check(interaction: discord.Interaction):
    usid = interaction.user.id

    with open("data.json", "r") as f:
            data = json.load(f)

    if usid not in data:
        await interaction.response.send_message("mate, REGISTER YOURSELF BY THE SLASH COMMAND")
        return

    crb = data["usid"]["currentmoney"]
    used = data["usid"]["usedmoney"]
    mnyin = data["usid"]["moneyin"]
    mnyout = data["usid"]["moneyout"]
    transaction = data["usid"]["transactionhistory"]

    await interaction.response.send_message(f"your current balance is {crb}, used money is {used}, money in is {mnyin}, money out is {mnyout}, transaction history is {transaction}")

