
import discord
from discord.ext import commands

import guild_config


class Config(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.group(name="config", invoke_without_command=True)
    @commands.guild_only()
    @commands.has_permissions(administrator=True)
    async def config_(self, ctx):
        await ctx.send(
            "**Mei Mei Bot Configuration**\n\n"
            "`m!config ticketroles @Role [@Role ...]` - roles for new tickets\n"
            "`m!config staffroles @Role [@Role ...]` - roles allowed to use staff commands\n"
            "`m!config ticketlog #channel` - closed-ticket log channel\n"
            "`m!config logchannel #channel` - general log channel\n"
            "`m!config mutedrole @Role [@Role ...]` - muted roles\n"
            "`m!config memberrole @Role [@Role ...]` - default member roles\n"
            "`m!config airole @Role [@Role ...]` - roles allowed to use AI\n"
            "`m!config exemptrole @Role [@Role ...]` - roles ignroed by meimeibot\n"
            "`m!config debaterrole @Role [@Role ...]` - roles allowed to debate\n"
            "`m!config debatechannel #channel` - formal debate channel\n"
            "`m!config hereticrole @Role [@Role ...]` - role for heretics\n"
            "`m!config show` - display current configuration"
        )

    @config_.command(name="ticketroles")
    async def ticketroles(self, ctx, *roles: discord.Role):
        if not roles:
            return await ctx.reply(
                "Mention at least one role: `m!config ticketroles @Moderator @Admin`"
            )

        guild_config.set_ticket_roles(
            ctx.guild.id, [role.id for role in roles]
        )

        await ctx.reply(
            "New tickets will now ping and be visible to: "
            + ", ".join(role.mention for role in roles)
        )

    @config_.command(name="staffroles")
    async def staffroles(self, ctx, *roles: discord.Role):
        if not roles:
            return await ctx.reply(
                "Mention at least one role: `m!config staffroles @Moderator @Admin`"
            )

        guild_config.set_staff_roles(
            ctx.guild.id, [role.id for role in roles]
        )

        await ctx.reply(
            "Staff roles updated: "
            + ", ".join(role.mention for role in roles)
        )

    @config_.command(name="ticketlog")
    async def ticketlog(self, ctx, channel: discord.TextChannel):
        guild_config.set_ticket_log_channel(ctx.guild.id, channel.id)
        await ctx.reply(
            f"Closed tickets will now be logged in {channel.mention}"
        )

    @config_.command(name="logchannel")
    async def logchannel(self, ctx, channel: discord.TextChannel):
        guild_config.set_log_channel(ctx.guild.id, channel.id)
        await ctx.reply(f"Logs will now be sent to {channel.mention}")

    @config_.command(name="mutedrole")
    async def mutedrole(self, ctx, *roles: discord.Role):
        if not roles:
            return await ctx.reply(
                "Mention at least one role: `m!config mutedrole @Muted`"
            )

        guild_config.set_muted_role(
            ctx.guild.id, [role.id for role in roles]
        )

        await ctx.reply(
            "Muted roles updated: "
            + ", ".join(role.mention for role in roles)
        )

    @config_.command(name="memberrole")
    async def memberrole(self, ctx, *roles: discord.Role):
        if not roles:
            return await ctx.reply(
                "Mention at least one role: `m!config memberrole @Member`"
            )

        guild_config.set_member_role(
            ctx.guild.id, [role.id for role in roles]
        )

        await ctx.reply(
            "Member roles updated: "
            + ", ".join(role.mention for role in roles)
        )

    @config_.command(name="airole")
    async def airole(self, ctx, *roles: discord.Role):
        if not roles:
            return await ctx.reply(
                "Mention at least one role: `m!config airole @AI`"
            )

        guild_config.set_ai_role(
            ctx.guild.id, [role.id for role in roles]
        )

        await ctx.reply(
            "AI roles updated: "
            + ", ".join(role.mention for role in roles)
        )

    @config_.command(name="exemptrole")
    async def exemptrole(self, ctx, *roles: discord.Role):
        if not roles:
            return await ctx.reply(
                "Mention at least one role: `m!config exemptrole @Exempt`"
            )

        guild_config.set_exempt_role(
            ctx.guild.id, [role.id for role in roles]
        )

        await ctx.reply(
            "Exempt roles updated: "
            + ", ".join(role.mention for role in roles)
        )

    @config_.command(name="debaterrole")
    async def debaterrole(self, ctx, *roles: discord.Role):
        if not roles:
            return await ctx.reply(
                "Mention at least one role: `m!config debaterrole @Debater`"
            )

        guild_config.set_debater_role(
            ctx.guild.id, [role.id for role in roles]
        )

        await ctx.reply(
            "Debater roles updated: "
            + ", ".join(role.mention for role in roles)
        )

    @config_.command(name="debatechannel")
    async def debatechannel(
        self, ctx, channel: discord.TextChannel
    ):
        guild_config.set_debate_channel(
            ctx.guild.id, channel.id
        )

        await ctx.reply(
            f"Formal debates will now occur in {channel.mention}"
        )

    @config_.command(name="hereticrole")
    async def hereticrole(self, ctx, *roles: discord.Role):
        if not roles:
            return await ctx.reply(
                "Mention at least one role: `m!config hereticrole @Heretic"
            )

            guild_config.set_heretic_role(
                ctx.guild.id, [role.id for role in roles]
            )

            await ctx.reply(
                "Debater roles updated: "
                + ", ".join(role.mention for role in roles)
            )


    @config_.command(name="show")
    async def show(self, ctx):
        cfg = guild_config.get_guild_config(ctx.guild.id)

        def role_list(role_ids):
            if not role_ids:
                return "*Not set*"

            return ", ".join(
                f"<@&{role_id}>" for role_id in role_ids
            )

        def channel_value(channel_id):
            return (
                f"<#{channel_id}>"
                if channel_id
                else "*Not set*"
            )

        embed = discord.Embed(
            title=f"Configuration for {ctx.guild.name}",
            color=discord.Color.blurple()
        )

        embed.add_field(
            name="Ticket roles",
            value=role_list(cfg["ticket_roles"]),
            inline=False
        )

        embed.add_field(
            name="Staff roles",
            value=role_list(cfg["staff_roles"]),
            inline=False
        )

        embed.add_field(
            name="Ticket log channel",
            value=channel_value(cfg["ticket_log_channel"]),
            inline=False
        )

        embed.add_field(
            name="General log channel",
            value=channel_value(cfg["log_channel"]),
            inline=False
        )

        embed.add_field(
            name="Debate channel",
            value=channel_value(cfg["debate_channel"]),
            inline=False
        )

        embed.add_field(
            name="Muted roles",
            value=role_list(cfg["muted_role"]),
            inline=False
        )

        embed.add_field(
            name="Member roles",
            value=role_list(cfg["member_role"]),
            inline=False
        )

        embed.add_field(
            name="AI roles",
            value=role_list(cfg["ai_role"]),
            inline=False
        )

        embed.add_field(
            name="Exempt roles",
            value=role_list(cfg["exempt_role"]),
            inline=False
        )

        embed.add_field(
            name="Debater roles",
            value=role_list(cfg["debater_role"]),
            inline=False
        )

        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(Config(bot))
