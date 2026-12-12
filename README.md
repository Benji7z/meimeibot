# meimeibot

meimeibot is a discord bot programmed in discord.py,
featuring many server specific features

**# IMPORTANT**

Move all files from `data/examples/` into `data/`. The bot can and will give you the middle finger if it can't find its configuration files.

## Installation

```bash
python -m pip install -r requirements.txt
```

Keep in mind that there indeed are very server specific features.
You probably won't use them

I recommend you make environment variables for the needed API keys such as:

`DISCORD_BOT_TOKEN` - Create an application at [the discord developer hub](https://discord.com/developers/applications/) and grab your bot token.  
`GEMINI_API_KEY` - For the AI functionality (can be found in `cogs/ai.py`) 

## Launching the bot

Launch bot with

```bash
python main.py
```

## Launch bot using docker (recommended)

- Build & run 
*In the project root*

```bash
docker compose up -d --Build
```

- Run without building

```bash
docker start meimeibot
```

Keep in mind this only works if the docker container has already been built.

Feel free to contact me on discord `benji1278`  
