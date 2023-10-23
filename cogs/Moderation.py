from imports.date import datetime, timedelta
from imports.dis import commands, User, File, Option, build_embed, Embed, OptionChoice, Member, Permissions
from imports.utils import db, log
from imports.views import Punish

class Moderation(commands.Cog):
    def __init__(self, shigo):
        self.shigo = shigo

    @commands.Cog.listener()
    async def on_ready(self):
        log.LOGGER.info("Moderation Commands Loaded & Ready!")

    @commands.slash_command(name="ban", description="Ban a member from the server", usage="/ban user reason", default_member_permissions=Permissions(administrator=True))
    async def ban(self, ctx, user: Option(Member, description="Member to punish", name="member", required=True), 
        reason: Option(str, description="Punishment reason", name="reason", required=False, default=None),
        delete_messages: Option(
                int,
                description="Delete messages in the past hours/days?",
                choices=[
                    OptionChoice(name="1hr", value=3600),
                    OptionChoice(name="6hrs", value=21600),
                    OptionChoice(name="12hrs", value=43200),
                    OptionChoice(name="1d", value=86400),
                    OptionChoice(name="3d", value=259200),
                    OptionChoice(name="7d", value=604800),
                ],
                default=None,
                required=False
            )
    ):
        await ctx.defer()
        await self.buildPunishments(ctx, 0, user, reason, delete_messages)
    
    @commands.slash_command(name="kick", description="Kick a member from the server", usage="/kick user reason", default_member_permissions=Permissions(administrator=True))
    async def kick(self, ctx, user: Option(Member, description="Member to punish", name="member", required=True), 
        reason: Option(str, description="Punishment reason", name="reason", required=False, default=None)
    ):
        await ctx.defer()
        await self.buildPunishments(ctx, 1, user, reason)

    @commands.slash_command(name="timeout", description="Timeout a member from the server", usage="/timeout user reason duration", default_member_permissions=Permissions(manage_channels=True))
    async def timeout(self, ctx, user: Option(Member, description="Member to punish", name="member", required=True), 
        reason: Option(str, description="Punishment reason", name="reason", required=False, default=None),
        hours: Option(int, description="Hours to wait until the timeout ends", name="hours", required=False, min_value=1, default=0),
        minutes: Option(int, description="Minutes to wait until the timeout ends", name="minutes", required=False, min_value=1, default=0),
        seconds: Option(int, description="Seconds to wait until the timeout ends", name="seconds", required=False, min_value=15, default=0)
    ):
        if hours == minutes == seconds == 0:
            return await ctx.respond("Provide atleast one of those following: hours/minutes/seconds", ephemeral=True)
        await ctx.defer()
        h_word = 'hours' if hours > 1 else 'hour'
        m_word = 'minutes' if minutes > 1 else 'minute'
        s_word = 'seconds' if seconds > 1 else 'second'
        duration_text = \
        f"\nDuration: {(f'{hours} {h_word}') if hours else ''}{', ' if minutes and seconds and hours else ''}\
        {' and ' if (hours and minutes and not seconds) or (hours and seconds and not minutes) else ''}\
        {(f'{minutes} {m_word}') if minutes else ''}\
        {' and ' if minutes and seconds else ''}\
        {(f'{seconds} {s_word}') if seconds else ''}"
        await self.buildPunishments(ctx, 2, user, reason, duration_text=duration_text, timeout_duration=timedelta(hours=hours, minutes=minutes, seconds=seconds))
    
    async def buildPunishments(self, ctx, action, user, reason, duration_text='', timeout_duration=None, delete_messages=None):
        keys = { 0: ["BAN", "banned"], 1: ["KICK", "kicked"], 2: ["TIMEOUT", "timeouted"]}
        embed_for_user = build_embed(
            title=f"You got {keys.get(action, 'NONE')[1]} from {ctx.guild.name}",
            footer=f"Action was taken by: {ctx.author.mention}",
            description=f"Reason for the punishment: ```{reason}```" if reason is not None else Embed.Empty
        )
        embed_confirmation = build_embed(
            title="Action confirmation",
            description=f"Action: **{keys.get(action, 'NONE')[0]}** {user.mention}{duration_text}\nReason:\
                ```{reason if reason is not None else 'No reason was given.'}```"
        )
        view = Punish(ctx, embed=embed_confirmation, embed_to_user=embed_for_user, user=user, action=action, reason=reason, delete_msgs=delete_messages, timeout_duration=timeout_duration)
        view.interaction = await ctx.respond(embed=embed_confirmation, view=view)

def setup(shigo):
    shigo.add_cog(Moderation(shigo))