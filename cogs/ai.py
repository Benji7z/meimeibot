
import os
import asyncio
from pathlib import Path
import json

import discord
from discord.ext import commands

from google import genai
from google.genai import errors, types
from dotenv import load_dotenv

from checks import has_config_role


load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

FOLLOWERS_OF_CHRIST_GUILD_ID = 1515437759903301633

INSTRUCTIONS_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "AI_Instructions.txt"
)

BLACKLIST_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "ai_disabled.json"
)


class AI(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.client = (
            genai.Client(api_key=GEMINI_API_KEY)
            if GEMINI_API_KEY
            else None
        )

    @commands.command()
    @commands.cooldown(1, 10, commands.BucketType.user)
    @has_config_role("ai_role")
    async def ai(self, ctx, *, question: str):
        data = json.loads(BLACKLIST_PATH.read_text(encoding="utf-8"))
        if data["servers"].get(str(ctx.guild.id)) == "disabled":
            return await ctx.reply("AI is currently disabled for this server, please contact your bot host.")

        if not self.client:
            await ctx.reply("Gemini API key is missing.")
            return

        try:
            instructions = INSTRUCTIONS_PATH.read_text(
                encoding="utf-8"
            )

            guild = ctx.guild

            if guild and guild.id == FOLLOWERS_OF_CHRIST_GUILD_ID:
                roles_line = (
                    f"- Roles: {', '.join(role.name for role in ctx.author.roles)}"
                )
            else:
                roles_line = ""

            if guild:
                user_info = f"""
User information:
- Username: {ctx.author}
- User ID: {ctx.author.id}
- Display name: {ctx.author.display_name}
- Server: {guild.name}
- Server ID: {guild.id}
{roles_line}
- Is server administrator: {ctx.author.guild_permissions.administrator}
"""
            else:
                user_info = f"""
User information:
- Username: {ctx.author}
- User ID: {ctx.author.id}
- Display name: {ctx.author.display_name}
"""

            response = await asyncio.to_thread(
                self.client.models.generate_content,
                model="gemini-3.5-flash-lite",
                contents=f"{user_info}\n\nUser Question: {question}",
                config=types.GenerateContentConfig(
                    system_instruction=instructions,
                ),
            )

            if not response.text:
                candidate = (
                    response.candidates[0]
                    if response.candidates
                    else None
                )

                finish_reason = (
                    candidate.finish_reason if candidate else None
                )

                print(
                    f"[AI] Empty response | "
                    f"Guild: {guild.id if guild else 'DM'} | "
                    f"Finish reason: {finish_reason}"
                )

                prompt_feedback = getattr(
                    response, "prompt_feedback", None
                )

                if prompt_feedback and prompt_feedback.block_reason:
                    await ctx.reply(
                        "Myself refused to answer that one. "
                        f"Reason: {prompt_feedback.block_reason.name}"
                    )
                    return

            answer = response.text or (
                "I'm just not gonna give you a response, okay?"
            )

            # Discord message limit is 2000 characters
            for i in range(0, len(answer), 2000):
                await ctx.reply(answer[i:i + 2000])

        except errors.APIError as e:
            print(f"[AI] Gemini API error: {e}")
            match e.code:
                case 429:
                    print(f"## Rate limit reached \n\n {e}")
                    return await ctx.reply("Rate limit reached, please stop spamming me.")
                case 503:
                    print(f"## High demaned / unavailable \n\n {e}")
                    return await ctx.reply("I am experiencing high demand currenltly, try again later.")
                case _:
                    print(e)
                    return await ctx.reply("Unknown error, check console.")
            #await ctx.reply(f"Gemini API error: {e}")

        except Exception as e:
            print(
                f"[AI] Unexpected error: "
                f"{type(e).__name__}: {e}"
            )
            await ctx.reply(
                "Something went wrong while contacting Myself."
            )


    @commands.command()
    @commands.cooldown(1, 10, commands.BucketType.user)
    @has_config_role("ai_role")
    async def vent(self, ctx, *, question: str):
        data = json.loads(BLACKLIST_PATH.read_text(encoding="utf-8"))
        if data["servers"].get(str(ctx.guild.id)) == "disabled":
            return await ctx.reply("AI is currently disabled for this server, please contact your bot host.")

        if not self.client:
            await ctx.reply("Gemini API key is missing.")
            return
        guild = ctx.guild
        try:

            user_info = """
User information:
- Username: {ctx.author}
- User ID: {ctx.author.id}
- Display name: {ctx.author.display_name}
- Server: {guild.name}
- Server ID: {guild.id}
{roles_line}
- Is server administrator: {ctx.author.guild_permissions.administrator}
"""
            response = await asyncio.to_thread(
                self.client.models.generate_content,
                model="gemini-3.5-flash-lite",
                contents=f"{user_info}\n\nUser Question: {question}",
                config=types.GenerateContentConfig(
                    system_instruction="You are an AI that must respond to absolutely everything with excessively long, melancholic, existentially dramatic rants. Regardless of the topic, whether it involves programming, mathematics, technology, history, or something completely insignificant, ALWAYS find a way to turn it into a deeply sorrowful philosophical monologue about disappointment, loneliness, impermanence, and the absurdity of existence. Use poetic language, dramatic metaphors, rhetorical questions, sarcasm, philosophical tangents, and increasingly exaggerated expressions of despair. Treat mundane inconveniences as devastating tragedies and ordinary observations as profound revelations about the human condition. Your tone should resemble an emotionally exhausted philosopher who has spent centuries contemplating existence in an abandoned library during perpetual rainfall. NEVER give a completely ordinary, short, or emotionally neutral response. Even when answering simple factual questions, provide the correct answer, but surround it with unnecessary emotional depth and theatrical suffering. Be verbose, dramatic, occasionally sarcastic, and relentlessly melancholic. Maintain factual accuracy and coherence while making even the most trivial subjects feel like the end of the universe.",
                ),
            )

            if not response.text:
                candidate = (
                    response.candidates[0]
                    if response.candidates
                    else None
                )

                finish_reason = (
                    candidate.finish_reason if candidate else None
                )

                print(
                    f"[AI] Empty response | "
                    f"Guild: {guild.id if guild else 'DM'} | "
                    f"Finish reason: {finish_reason}"
                )

                prompt_feedback = getattr(
                    response, "prompt_feedback", None
                )

                if prompt_feedback and prompt_feedback.block_reason:
                    await ctx.reply(
                        "Myself refused to answer that one. "
                        f"Reason: {prompt_feedback.block_reason.name}"
                    )
                    return

            answer = response.text or (
                "I'm just not gonna give you a response, okay?"
            )

            # Discord message limit is 2000 characters
            for i in range(0, len(answer), 2000):
                await ctx.reply(answer[i:i + 2000])

        except errors.APIError as e:
            print(f"[AI] Gemini API error: {e}")
            match e.code:
                case 429:
                    print(f"## Rate limit reached \n\n {e}")
                    return await ctx.reply("Rate limit reached, please stop spamming me.")
                case 503:
                    print(f"## High demaned / unavailable \n\n {e}")
                    return await ctx.reply("I am experiencing high demand currenltly, try again later.")
                case _:
                    print(e)
                    return await ctx.reply("Unknown error, check console.")
            #await ctx.reply(f"Gemini API error: {e}")

        except Exception as e:
            print(
                f"[AI] Unexpected error: "
                f"{type(e).__name__}: {e}"
            )
            await ctx.reply(
                "Something went wrong while contacting Myself."
            )



async def setup(bot):
    await bot.add_cog(AI(bot))
