# Discord Bot!
a discord bot, random one with purpose of maybe make a quote and search your internet data

### A Discord bot with random things (commands).

Hello everyone! This is a Discord bot that I made with my own mind and no brain outsourcing. It's really random, and it has so many functions, such as economics and even gambling. It needs a Hack Club AI key for some AI authorization. It won't solve any of your problems — well, maybe if you don't know how to make a Discord bot, which is a really small parameter.

![Project Screenshot](screenshot.png)

## getting started
### dependencies:
python 3.14 or newer
arch linux (i developed it here idk in another OS)
virtual environtment if possible to avoid some issues (dependency)
pillow
discord.py
openrouter
requests


## Installation

**First:** Download `main.py` if you want harsh way (setup ey.json and more) or clone the repository for more convinient use:

```bash
git clone https://github.com/Rahmat-Altamis/discordts
```

And IDK, but apparently I'm on Arch Linux, which needs some "specialization" for installing the libraries.
First, create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Or generally speaking, just make a virtual environment and then install some libraries with pip:

```bash
pip install discord.py
pip install openrouter
pip install pillow
pip install requests
```

Then, input your tokens in `ey.json`, which contains:

```json
{
    "hckey": "your hackclub AI key",
    "keydc": "your discord bot token"
}
```
*note the ey.json template is not always prepared like that and sometimes could not be filled yet
after that you could run by:
```python main.py```

### Code function
code fucntion

main.py = the main code
ey.json = for key use
data.js = where data stored

the rest is probably gitignore or readme or my test platform


## Functions

This is the command list for the bot:

| Command | Description |
|---|---|
| `/hello` | Say hello to the bot. Not really an introduction, though. |
| `/help` | It would joke that it's new there. |
| `/meme` | Give some jokes??? Well, that's not funny. |
| `/register` | Register your name for other functions such as gambling and MORE. |
| `/money input` | Input your income money. |
| `/money` | Input the money you use. |
| `/randomjokes` | From `shortjokes.csv`, it picks a random number and imports a joke from the data. |
| `/crowdfunding` | Ask the crowd for gamble money. |
| `/redbluegamble` | Gamble for red or blue. It would double the money you input if you win. |
| `/gambleroullete` | Gamble in roulette. It would multiply your money by 8. |
| `/gamblecheck` | Check your gambling balance (yes, it's different from the regular money balance). |
| `/aillm` | Ask AI about things you input. |
| `/walletroast` | Ask AI to roast your wallet via Hack Club AI. |
| `/walletcheck` | Check your wallet balance, the regular one, not the gambling balance. |
| `/resolutioncheck` | Check image resolution and scale. |
| `/quotebasic` | Use Pillow to make a quote image with your profile photo. |
| `/imagemake` | From Hack Club AI: import image—well, just kidding. It makes AI images using your Hack Club balance or the default one. You can also input your own prompt. |
| `/userwheel` | Well, if you played TOD (Truth or Dare), it chooses one person with a bottle. Apparently, when you have faraway friends, you could use this function. |
| `/whoami` | Ask AI/LLM to search about you, or more into searching your digital account and steps (also using your discord account description). |



## help

To be honest, IDK if this uses AI or not. Why? I don't remember all the commands.
For some inspiration, I usually search for things on Stack Overflow, understand how they work (or maybe try them), and apply them to my code with major changes, of course.For example, if I search for "wheel name for Discord bot", it could be an article from early 2023 that uses old Discord commands, or it might not be relevant because of how niche the topic is. So I usually split my searches into smaller questions, like "how to import active user list Discord" and similar queries. I don't get a real answer in one click because I need to learn and understand how to integrate it into my code.
note: ive host it on the vps, it might need some changes in library and venv settings Also, this README is really written by me, but it's still rough. I'm gonna ask AI to wrap it into a good layout, but never change more than that. Maybe you could see it because I will do a double commit for it!

new note: the whoami i use a github code and just copy pasted it because it works and the slash updater

So yea!

## license
this project is licensed under my name (rnabilalt) License - see the LICENSE.md for more detailed things!
