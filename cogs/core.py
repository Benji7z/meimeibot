import threading
import re

import discord
from discord.ext import commands

import config
import state
import guild_config
from utils import isBlocked



class Core(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.bot.add_check(self.block_role)

    def block_role(self, ctx):
        return not isBlocked(ctx.author)

    # ---------------- Error handling ----------------


    @commands.Cog.listener()
    async def on_command_error(self, ctx, error):
        import traceback

        original = getattr(error, "original", error)

        if isinstance(error, commands.CommandNotFound):
            return

        # Log EVERY command error before handling it
        print(
            f"\n[COMMAND ERROR] {type(original).__name__}: {original}\n"
            f"Command: {ctx.command}\n"
            f"Author: {ctx.author} ({ctx.author.id})\n"
            f"Guild: {ctx.guild}\n"
            f"Message: {ctx.message.content}\n",
            flush=True
        )

        traceback.print_exception(
            type(original),
            original,
            original.__traceback__
        )

        if isinstance(error, commands.CommandOnCooldown):
            await ctx.reply(
                f"Cooldown! Try again in {error.retry_after:.1f}s."
            )
        elif isinstance(error, commands.MissingPermissions):
            await ctx.reply("You don't have the required permissions.")
        elif isinstance(error, commands.MissingAnyRole):
            await ctx.reply("You're missing the required role(s).")
        elif isinstance(error, commands.MissingRequiredArgument):
            await ctx.reply("You're missing a required argument.")
        elif isinstance(error, commands.BadArgument):
            await ctx.reply(f"Invalid argument: {error}")
        elif isinstance(error, commands.CheckFailure):
            await ctx.reply("You aren't allowed to use this command.")
        else:
            await ctx.reply("An unexpected error occurred.")


    # ---------------- Events ----------------

    @commands.Cog.listener()
    async def on_guild_channel_create(self, channel):
        if channel.name.lower().startswith("ticket"):
            return

        roles = guild_config.get_configured_roles(channel.guild, "muted_role")

        if not roles:
            return

        for role in roles:
            if isinstance(channel, discord.TextChannel):
                await channel.set_permissions(
                    role,
                    send_messages=False,
                    add_reactions=False,
                    create_public_threads=False,
                    create_private_threads=False,
                    send_messages_in_threads=False,
                    attach_files=False,
                    embed_links=False,
                )
            elif isinstance(channel, discord.VoiceChannel):
                await channel.set_permissions(
                    role,
                    speak=False,
                    request_to_speak=False,
                    connect=False,
                )


    @commands.Cog.listener()
    async def on_member_join(self, member):
        await state.general_chat.send(
            f"Welcome {member.mention}! "
            f"You can get additional roles in {state.roles_channel.mention} "
            f"Please read the rules in {state.rules_channel.mention} "
            f"And if you have an issue create a ticket!"
        )

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot:
            return

        if isBlocked(message.author):
            return

        if any(user.id == config.DEPRECATED_XIAM_ID for user in message.mentions):
            await message.reply(
                f"This account is deprecated. Use {state.xiam.mention}"
            )
            
        if message.content.startswith(("M!", "/M!", "/m!", "/m", "/M")):
            await message.reply("`m!` is the correct prefix.")
            
    @commands.Cog.listener()
    async def on_guild_role_update(self, before, after):
        if not before.permissions.administrator and after.permissions.administrator:
            permissions = after.permissions
            permissions.administrator = False
            await after.edit(reason="Automatic raid detection: role granted admin permissions.",permissions=permissions)
        
    @commands.Cog.listener()
    async def on_ready(self):
        state.guild = self.bot.get_guild(config.GUILD_ID)

        if state.guild is None:
            print("Guild not found.")
            return

        state.general_chat = self.bot.get_channel(config.GENERAL_CHAT_ID)
        state.roles_channel = self.bot.get_channel(config.ROLES_CHANNEL_ID)
        state.rules_channel = self.bot.get_channel(config.RULES_CHANNEL_ID)

        guild_config.seed_defaults()

        try:
            state.xiam = await self.bot.fetch_user(config.XIAM_ID)
        except discord.NotFound:
            state.xiam = None

        print(f"Logged in as {self.bot.user}")

        if not state.thread_started:
            threading.Thread(
                target=temperature_monitor,
                daemon=True
            ).start()

            state.thread_started = True


async def setup(bot):
    await bot.add_cog(Core(bot))
