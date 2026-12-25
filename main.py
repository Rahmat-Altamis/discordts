import io
import asyncio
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
from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont
import requests
import base64

with open("ey.json", "r") as inp:
        dta = json.load(inp)

hcikey = dta["keyhc"]
dckey = dta["dckey"]
    


client = OpenRouter(
    api_key=("KEYES", ""),
    server_url="https://ai.hackclub.com/proxy/v1",
)


intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.presences = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

@bot.tree.command(name="hello", description="Say hello to the bot")
async def hello(interaction: discord.Interaction): await interaction.response.send_message(f"Hello, {interaction.user.mention}! im YEti TRYstd bot nice to meet you :)")

@bot.tree.command(name="help", description="Get help with the bot commands")
async def help(interaction: discord.Interaction): await interaction.response.send_message("idk brother/sister im new here")

@bot.tree.command(name="meme", description="daily quote??")
async def quote(interaction: discord.Interaction): await interaction.response.send_message("Every time we get knocked down, we get our asses back up. Every time we take one step back, we turn around and take three steps forward")


@bot.tree.command(name="ping", description="ping the bot")
async def ping(interaction: discord.Interaction): await interaction.response.send_message("PING")

@bot.tree.command(name="register", description="used to register your account in bot money tracker")
async def regist(interaction: discord.Interaction):
    names = interaction.user.name
    usid  = interaction.user.id

    with open("data.json", "r") as reg:
        data = json.load(reg)

    if str(usid) in data:
        await interaction.response.send_message("you can't double register mate")
        return
    else:
        data[str(usid)] = {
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

        
    await interaction.response.send_message(f"registered as:{names} with id of {usid}")

@bot.tree.command(name="moneyinput", description="well used to add money to your account!")
@app_commands.describe(monyinsource="money source :)", hwmnymoney="how many did you get brother")
async def moneyin(interaction: discord.Interaction, monyinsource: str, hwmnymoney: int = 0):
    usid = interaction.user.id    

    with open("data.json", "r") as input:
        data = json.load(input)

    usid = str(usid)

    if usid not in data:
        await interaction.response.send_message("dude register first")
        return

    if hwmnymoney < 0:
        await interaction.response.send_message("what? are you inputing wind or something")
        return

    if usid in data:
        data[usid]["currentmoney"] += hwmnymoney
        data[usid]["moneyin"] += hwmnymoney
        data[usid]["transactionhistory"]["subjects"].append(monyinsource)
        data[usid]["transactionhistory"]["usedin"].append("in")
        data[usid]["transactionhistory"]["date"].append(datetime.now().isoformat())

        argh = data[usid]["currentmoney"]
        desu = data[usid]["usedmoney"]

        with open("data.json", "w") as json:
            json.dump(data, json, indent= 3)

        await interaction.response.send_message(f"inputted data of {hwmnymoney} with source of {monyinsource} you could acces or see your money with check commands")
        await interaction.followup.send(f"currentmoney: {argh}, used money {desu}, money in {data[usid]['moneyin']}")


@bot.tree.command(name="money", description="this is used to note your money usage")
@app_commands.describe(
    rsnmoney="what do you spent buddy",
    usedmoney="how much do you spent ey?"
)
async def calculate(interaction: discord.Interaction, rsnmoney: str, usedmoney: int = 0):
    usid = str(interaction.user.id)
    names= interaction.user.name

    with open("data.json", "r") as f:
        data = json.load(f)

    if usid not in data:
        await interaction.response.send_message("well i guess you new here, register first then some here again to spend some")
        return

    if usedmoney < 0:
        await interaction.response.send_message("another day, another people spend air from their wallet")
        return

    curent = data[usid]["currentmoney"]

    if curent<0:
        await interaction.response.send_message("well with a respect and more more respect, your money is zero currently, SO GO GET A JOB BUDDY!")
        return

    if curent<usedmoney:
        current = data[usid]["currentmoney"]
        usdmoney = data[usid]["usedmoney"]
        
        nowmoney = current - usedmoney
        newusedmoney = usdmoney + usedmoney
        
        data[usid]["currentmoney"] = nowmoney
        data[usid]["usedmoney"] = newusedmoney
        data[usid]["transactionhistory"]["subjects"] .append(rsnmoney)
        data[usid]["transactionhistory"]["usedin"].append("out")
        data[usid]["transactionhistory"]["date"].append(datetime.now().isoformat())
        data[usid]["moneyout"] += usedmoney
        
        with open("data.json", "w") as json:
            json.dump(data, json, indent= 3)
        
        await interaction.response.send_message(f"i mean you could use someone money right??? i hope youre not in debt though because your money now is {nowmoney}")
        return

    current = data[usid]["currentmoney"]
    usdmoney = data[usid]["usedmoney"]
    
    nowmoney = current - usedmoney
    newusedmoney = usdmoney + usedmoney


    data[usid]["currentmoney"] = nowmoney
    data[usid]["usedmoney"] = newusedmoney
    data[usid]["transactionhistory"]["subjects"] .append(rsnmoney)
    data[usid]["transactionhistory"]["usedin"].append("out")
    data[usid]["transactionhistory"]["date"].append(datetime.now().isoformat())
    data[usid]["moneyout"] += usedmoney

    with open("data.json", "w") as json:
     json.dump(data, json, indent= 3)

    await interaction.response.send_message(f"data in for new transaction {names}!, keep spending your money its chrismast time!")
    await interaction.followup.send(f"currentmoney: {nowmoney}, used money {newusedmoney}, money in {data[usid]['moneyin']} and with the newest out of {usedmoney} with a reason of {rsnmoney}")

@bot.tree.command(name="randomjokes", description="use 23910 joke example from kaggle, use randint to choose one")
async def hello(interaction: discord.Interaction):

    with open('shortjokes.csv', mode='r', newline='',) as file:
        reader = csv.reader(file)
        rows = list(reader)

        if not rows:
            await interaction.response.send_message("the joke file is empty")
            return
        number = random.randrange(len(rows))
        response = rows[number][1] if len(rows[number]) > 1 else rows[number][0]

    await interaction.response.send_message(f"{response}")
    return

@bot.tree.command(name="crowdfunding", description="collecting money to gamble (this is not for economics slash system)")
async def crowdfund(interaction: discord.Interaction):
    usid = str(interaction.user.id)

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
    data[usid]["lastfund"].append(datetime.now().isoformat())

    with open("data.json", "w") as json:
     json.dump(data, json, indent= 3)

    await interaction.response.send_message(f"the crowd fund you {crowdfunded} your balance is now {currgamblemoney}, LETS GO GAMBLING!")



@bot.tree.command(name="redorbluegamble", description="well obviously, gambling you have 2 choice which double or nothing!")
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

    
@bot.tree.command(name="gambleroullete", description="gamble your money in roullete wheel (1-8) with up to 8x multiplier")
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

@bot.tree.command(name="gamblecheck", description="i mean you wanna gamble but dont know your financial condition right? check it")
async def chick(interaction: discord.Interaction):
    usid = interaction.user.id
    name = interaction.user.name

    with open("data.json", "r") as f:
            data = json.load(f)

    if usid not in data:
        await interaction.response.send_message("mate, register yourself by /register")
        return

    gamblemoney= data[usid]["gamblemoney"]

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

@bot.tree.command(name="aillm", description="ask him maybe he could give you candy for new year")
@app_commands.describe(prompt="ask him anything")
async def ai(interaction: discord.Interaction, prompt:str):
    await interaction.response.defer()
    response = await asyncio.to_thread(
        client.chat.send,
        model="qwen/qwen3-32b",
        messages=[{"role": "user", "content": prompt}],
        stream=False,
    )

    await interaction.followup.send(f"{response.choices[0].message.content}")
    return

@bot.tree.command(name="walletroast", description="what if an LLM roast your wallet?")
async def roast(interaction: discord.Interaction):
    usid = str(interaction.user.id)
    name = interaction.user.name

    with open("data.json", "r") as f:
         data = json.load(f)

    if usid not in data:
        await interaction.response.send_message("mate, the bot cant roast your wallet when you dont even have one here, register yourself")
        return

    wallet = data[usid]["currentmoney"]

    prompt = f"roast this wallet balance of {name} with detailed json in here: {wallet}: with a reason"

    await interaction.response.defer()
    response = await asyncio.to_thread(
        client.chat.send,
        model="qwen/qwen3-32b",
        messages=[{"role": "user", "content": prompt}],
        stream=False,
    )
    await interaction.followup.send(f"goodluck mate\n{response.choices[0].message.content}")

@bot.tree.command(name="walletcheck", description="check your wallet balance")
async def check(interaction: discord.Interaction):
    usid = str(interaction.user.id)

    with open("data.json", "r") as f:
            data = json.load(f)

    if usid not in data:
        await interaction.response.send_message("mate, REGISTER YOURSELF BY THE SLASH COMMAND")
        return

    crb = data[usid]["currentmoney"]
    used = data[usid]["usedmoney"]
    mnyin = data[usid]["moneyin"]
    mnyout = data[usid]["moneyout"]
    transaction = data[usid]["transactionhistory"]

    await interaction.response.send_message(f"your current balance is {crb}, used money is {used}, money in is {mnyin}, money out is {mnyout}, transaction history is {transaction}")

#bot.tree.command(name="ocr?", description="optical character recognition, idk try it yourself maybe it give you ginger bread")
#bot.tree.describe(image="upload your image here")
#sync def ocr(interaction: discord.Interaction, image: discord.Attachment):
#   if not image.content_type.startswith("image/"):
#       await interaction.response.send_message("MATE upload a valid IMAGE")
#       return

#

#   @bot.tree.command(name="made quote", description="make your own quate with image output")
#   @bot.tree.describe(quote="your quote", author="your name/surname")
#   async def quote(interaction: discord.Interaction, quote: str, author: str):
#    usid = interaction.user.id
#    name = interaction.user.name
#    disname = interaction.user.global_name
#    ava = interaction.user.display_avatar.url#
#
#
#       width, height = 1200, 630
#       canvs = image.new("RGB", (width, height), (0, 0, 0))
#
#       avatar =image.open(ava).convert("RGB")
#       avatar =imageOps.grayscale(avatar).convert("RGB")



@bot.tree.command(name="resolutioncheck", description="check your image resolution")
async def upld(interaction: discord.Interaction, image: discord.Attachment):
     if not image.content_type or not image.content_type.startswith("image/"):
        await interaction.response.send_message("mate, input an valid image please")
        return

     img = Image.open(io.BytesIO(await image.read()))

     await interaction.response.send_message(f"the size of the image is{img.size} with format of {img.format}")

@bot.tree.command(name="quotebasic", description="basic quote image")
async def qt(interaction: discord.Interaction, quote: str):
    name= interaction.user.name
    disname= interaction.user.global_name or name
    usid = interaction.user.id

    img = Image.open("template.jpg").convert("RGBA")
    wmimg = img.copy()
    drw = ImageDraw.Draw(wmimg)

    main = ImageFont.truetype("droidSans.ttf", 100)
    s1 = ImageFont.truetype("droidsans.ttf", 50)
    s2 = ImageFont.truetype("droidsans.ttf", 38)

    width, height = img.size
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    texts = [
        (quote, main),
        (name, s1),
        (disname, s2),
        (now, s1)
    ]

    total_height = 0
    for text, font in texts:
        bbox = drw.textbbox((0, 0), text, font=font)
        tth = bbox[3] - bbox[1]
        total_height += tth + 15

    total_height -= 15
    cury = (height - total_height) / 2

    for text, font in texts:
        bbox = drw.textbbox((0, 0), text, font=font)
        ttw = bbox[2] - bbox[0]
        tth = bbox[3] - bbox[1]
        x = (width - ttw) / 2

        drw.text(
            (x, cury - bbox[1]), text, fill=(255, 255, 255, 255), font=font
        )
        cury += tth + 15

    output = f"output{usid}.jpg"
    wmimg.convert("RGB").save(output)

    await interaction.response.send_message(file=discord.File(output))

@bot.tree.command(name="imagemake", description="make an image via AI; you can provide your own Hack Club key")
@app_commands.describe(hcaikey="your hackclub AI key (optional)", prompt="your ai image prompt")
async def eai(interaction: discord.Interaction, prompt: str, hcaikey: str | None = None):
    key = hcaikey or hcikey
    if not key:
        await interaction.response.send_message("Hack Club API key is not configured.")
        return

    headers = {
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "google/gemini-nano-banana-3",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "modalities": ["image", "text"],
        "image_config": {
            "aspect_ratio": "16:9"
        }
    }

    await interaction.response.defer()
    response = await asyncio.to_thread(
        requests.post,
        "https://ai.hackclub.com/proxy/v1/chat/completions",
        headers=headers,
        json=payload,
        timeout=120
    )
    response.raise_for_status()
    result = response.json()
    image_url = result["choices"][0]["message"]["images"][0]["image_url"]["url"]

    base64_data = image_url.split(",", 1)[1]
    image_bytes = base64.b64decode(base64_data)

    imf = discord.File(
        io.BytesIO(image_bytes),
        filename="generatedimage.png"
    )

    await interaction.followup.send(file=imf)

@bot.tree.command(name="userwheel", description="choose one person from active people in the server")
async def trut(interaction: discord.interaction):
    guild = interaction.guild
    if guild is None:
        await interaction.response.send_message("this command only works inside a server")
        return

    act =[
        member for member in guild.members
        if not member.bot
        and member.status != discord.Status.offline
    ]

    if not act:
        await interaction.response.send_message("no active members are available in the member cache")
        return

    slect = random.choice(act)

    await interaction.response.send_message(f"well {slect} has been chosen goodluck")



@bot.tree.command(name="whoami", description="search about you")
async def whoami(interaction: discord.Interaction):
    usid= interaction.user.id
    usname= interaction.user.name
    gusname= interaction.user.global_name or usname

    prompt=f"who is {gusname}? Does this person have a GitHub account? Their Discord username is {usname}. Search the web for matching public information."

    if not hcikey:
        await interaction.response.send_message("Hack Club API key is not configured.")
        return

    await interaction.response.defer()
    response = await asyncio.to_thread(
        requests.post,
        "https://ai.hackclub.com/proxy/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {hcikey}",
            "Content-Type": "application/json"
        },
        json={
            "model": "muse-ember-1.1",
            "input": prompt,
            "tools": [
                {"type": "web_search"}
            ]
        },
        timeout=120
    )
    response.raise_for_status()
    print = response.json()

    await interaction.followup.send(f"your id is {usid} and the search results is {print}")

bot.run(dckey)