from imports.date import datetime, timedelta
from imports.dis import commands, User, File, Option, build_embed, Embed, OptionChoice, Member, Permissions, SlashCommandGroup
from imports.utils import db, log, asyncio, re, relativedelta

class Utility(commands.Cog):
    def __init__(self, shigo):
        self.shigo = shigo

    @commands.Cog.listener()
    async def on_ready(self):
        log.LOGGER.info("Utility Commands Loaded & Ready!")

    @commands.slash_command(name="clear", description="Clear an amount of messages from the chat", usage="/clear amount", default_member_permissions=Permissions(manage_messages=True))
    async def clear(self, ctx, amount: Option(int, description="Amount of messages", name="amount", required=True)):
        await ctx.defer(ephemeral=True)
        ctx.response_embed = build_embed(
            title="\🧹\💨 Channel cleared!",
            description=f"{amount} message(s) are dead gone",
            footer=f"Action performed by {ctx.author.name}"
        )
        await ctx.channel.purge(limit=amount, before=datetime.now())
        await ctx.respond(embed=build_embed(
            title="Job is done \🧹\💨\✅",
            description=f"Cleared {amount} message(s)"
        ))
        await asyncio.sleep(0.7)
        await ctx.channel.send(embed=ctx.response_embed, delete_after=4)

    reminder = SlashCommandGroup("reminder", "Remind you about anything")

    @reminder.command(name="create", description="Create a reminder for you in this server", usage="/reminder create message when private(optional)")
    async def create(
        self, ctx, 
        message: Option(str, description="label of your reminder", name="message", required=True),
        when: Option(str, description="exact/estimate date and time you want to be remindered of", name="when", required=True),
        private: Option(bool, description="creates this reminder privately, a secret between me and you", name="private", required=False, default=False)
    ):
        await ctx.defer(ephemeral=private)
        date = format_when(when)
        if not date:
            raise ValueError("No date loaded")
        today = datetime.now()
        embed = build_embed(
            title=f"\⏰ {'Our secret r' if private else 'R'}eminder set! \📅",
            description=f"I will remind you at: (yyyy/mm/dd, h\:m\:s)```{date.strftime('%Y/%m/%d, %H:%M:%S')}```about:```{message}```",
            footer=f"Created at {today.strftime('%Y/%m/%d, %H:%M:%S')}"
        )
        serverCollection = db['servers']
        result = serverCollection.find_one_and_update({"_id": ctx.guild_id}, {
            "$push": {f"reminder.{ctx.author.id}": {
                "m": message,
                "d": date.strftime('%Y-%m-%dT%H:%M:%SZ'),
                "c": ctx.channel_id
            }}
        })
        if result:
            await ctx.respond(embed=embed)

    @reminder.command(name="list", description="List the reminders that you have created until now", usage="/reminder list when(optional) private(optional)")
    async def list(self, ctx, 
        when: Option(str, description="exact/estimate date and time you want to be remindered of", name="when", required=False, default=None),
        private: Option(bool, description="lists the private reminders", name="private", required=False, default=False)
    ):
        await ctx.defer()
        serverCollection = db['servers']
        server = serverCollection.find_one({"_id": ctx.guild_id})
        user_reminders = []
        if "reminder" in server.keys():
            if f"{ctx.author_id}" in server["reminder"].keys():
                user_reminders = [reminder for reminder in server["reminder"][f"{ctx.author_id}"] if reminder["p"]==private]
        
        if not user_reminders:
            await ctx.respond(embed=build_embed(
                title=f"\⏰ No{' secret ' if private else ' '}reminders were found \❌",
                description=f"Create your first{' secret ' if private else ' '}reminder with:```/reminder create when{' private:True' if private else ''}```"
            ))
        
            

    @reminder.error
    async def reminder_error(self, ctx, error):
        await ctx.respond(embed=build_embed(
            title="\⏰ Reminder Command Usage \⚙️",
            description="""Greetings, dear user! I, Shigoto, your favorite discord bot, am thrilled to unveil one of my most enchanting abilities: crafting reminders. Imagine me as your cute personal time wizard, conjuring gentle nudges to keep you on track. Whether it's about that captivating novel you want to finish or an important meeting you can't afford to miss, I've got your back!

- **Message**: Finish to read the 10 novels about 10 mc that looks like the same but the plot runs different

I understand time in various forms and there is no need to fuss about specifics; if the date's not given, I'll assume it's today. But wait, there's more! I can even fathom estimations! Here's what it can handle in the 

- **When**:
 - **Precise Timestamps**: yyyy/mm/dd h\:m\:s
 - **Just Dates**: yyyy/mm/dd
 - **Only Times**: h\:m\:s
 - **Estimate**: x years, x months, x days, x hours, x minutes, x seconds (eg. 2 days and 5 minutes)

And here's the nifty part: there should be a span of at least ***10 seconds*** between now and your desired time. I ensure you're not rushing into things!

So, with me, Shigoto, by your side, conquering time is a splendid journey. Together, we shall harmonize your moments and make each one shine brightly!"""))
    
def format_when(when):
    when = re.sub(r'\s+', ' ', re.sub(r'[^0-9a-z\/: ]', ' ', when.strip().lower()))
    date = get_exact_date(when)
    if date: return date
    date = get_estimated_date(when)
    return date

def get_exact_date(format_this):
    date_and_hour_patterns = [
        r'\d{4}/\d{1,2}/\d{1,2} \d{1,2}:\d{1,2}:\d{1,2}',
        r'\d{4}/\d{1,2}/\d{1,2}',
        r'\d{1,2}:\d{1,2}:\d{1,2}'
    ]
    returned_date = False
    for i in range(0, len(date_and_hour_patterns)):
        if re.match(pattern=date_and_hour_patterns[i], string=format_this):
            if i == 0:
                returned_date = datetime.strptime(format_this, "%d/%m/%Y %H:%M:%S")
            elif i == 1:
                returned_date = datetime.strptime(format_this, "%d/%m/%Y")
            else:
                returned_date = get_today_date(format_this)
    return returned_date

def get_today_date(format_this):
    hour_s = format_this.split(':')
    today = datetime.now()
    estimated_date = datetime(
        year=today.year, month=today.month, day=today.day,
        hour=int(hour_s[0]), minute=int(hour_s[1]), second=int(hour_s[2])
    )
    return estimated_date if datetime.now()+timedelta(seconds=10) < estimated_date else False

def get_estimated_date(format_this):
    dah_patterns = {
        "years": r'(\d+) y',
        "months": r'(\d+) mo',
        "days": r'(\d+) d',
        "hours": r'(\d+) h',
        "minutes": r'(\d+) mi',
        "seconds": r'(\d+) s'
    }

    final_delta = {
        "years": 0,
        "months": 0,
        "days": 0,
        "hours": 0,
        "minutes": 0,
        "seconds": 0
    }
    today = datetime.now()
    added = False
    for typo in dah_patterns:
        match = re.search(dah_patterns[typo], format_this)
        if match:
            valor = int(match.group(1))
            final_delta[typo] = valor
            added = True

    if added:
        final_date = today + relativedelta(
            years=final_delta["years"],
            months=final_delta["months"],
            days=final_delta["days"],
            hours=final_delta["hours"],
            minutes=final_delta["minutes"],
            seconds=final_delta["seconds"]
        )

        return final_date
    
    return False

def setup(shigo):
    shigo.add_cog(Utility(shigo))