from imports.date import datetime
from imports.dis import commands, User, File, Option, build_embed
from imports.utils import db, log

class Owner(commands.Cog):
    def __init__(self, shigo):
        self.shigo = shigo

    @commands.Cog.listener()
    async def on_ready(self):
        log.LOGGER.info("Owner Commands Loaded & Ready!")

    @commands.slash_command(name="banperm", description="Ban a user from using the bots", usage="/banperm user", guild_ids=[1095376872914825318])
    async def banPerm(self, ctx, user: Option(User, description="User you want to ban", name="user", required=True)):
        userCollection = db['users']
        userdb = userCollection.find_one({"_id": user.id})
        if userdb:
            userCollection.update_one({"_id": userdb["_id"]}, {"$set": {"banned": True}})
            await ctx.respond("✅")
    
    @commands.slash_command(name="unbanperm", description="Unban a user from using the bots", usage="/unbanperm user", guild_ids=[1095376872914825318])
    async def unbanPerm(self, ctx, user: Option(User, description="User you want to unban", name="user", required=True)):
        userCollection = db['users']
        userdb = userCollection.find_one({"_id": user.id})
        if userdb:
            userCollection.update_one({"_id": userdb["_id"]}, {"$set": {"banned": False}})
            await ctx.respond("✅")

    @commands.slash_command(name="shigoto_logs", description="See the logs of shigoto", usage="/shigoto_logs date", guild_ids=[1095376872914825318])
    async def shigoto_logs(self, ctx, date: Option(str, description="Date of the logs (yyyy-mm-dd)", name="date", required=False, default=None)):
        try:
            if not date:
                date = str(datetime.today()).split(" ")[0]
                file = File("logs/logs_("+date+").log", "logs_("+date+").log")
                log.LOGGER.info("exporting logs...")
                await ctx.respond(file=file)
            else:
                file = File("logs/logs_("+date+").log", "logs_("+date+").log")
                log.LOGGER.info("exporting logs...")
                await ctx.respond(file=file)
        except FileNotFoundError:
                await ctx.respond("logs does not exist for this date...", ephemeral=True)
        except IndexError:
                await ctx.respond("index error occured???", ephemeral=True)

    @commands.slash_command(name="setbday", description="Set the birth date for someone", usage="/setbday user date", guild_ids=[1095376872914825318])
    async def setBirthday(self, ctx, 
            user: Option(User, description="User you want to set a birth date", name="user", required=True), 
            date: Option(str, description="Birthdate (mm-dd)", name="date", required=True)):
        userCollection = db["users"]
        userCollection.update_one({"_id": user.id}, {"$set": {
            "birthday": date
        }})
        embed = build_embed(
            title="\✅ New birthdate was set!",
            description=f"{user.mention} : {date}"
        )
        await ctx.responded(embed=embed)

    @commands.slash_command(name="sendbday", description="Sends the birthday message", usage="/sendbday", guild_ids=[1095376872914825318])
    async def sendbday(self, ctx):
        date = datetime.today()
        date = str(date).split(" ")[0]
        date = date.split("-")
        date =  date[1] + "-" + date[2]
        userCollection = db['users']
        users = userCollection.find({"birthday": date})
        ids = []
        for user in users:
            ids.append(user["_id"])
        if len(ids) > 0:
            textoDeParabens="Feliz aniversário"
            if len(ids) > 1:
                for id in ids:
                    textoDeParabens+=" <@"+str(id)+"> "
                textoDeParabens+="🎉🎉🎉\nTudo de bom pra vocês ❤️ ❤️ ❤️\nEspero que o dia de vocês seja especial, toma aqui um presente 😘"
            else:
                textoDeParabens+= " <@"+str(ids[0])+"> 🎉🎉🎉🎉🎉🎉\nTudo de bom pra você querido ❤️ ❤️ ❤️\nEspero que seu dia seja especial, toma aqui um presente 😘"
            try:
                await self.general.send(textoDeParabens)
            except Exception:
                self.general = await self.shigo.fetch_channel(838921616825909268)
                await self.general.send(textoDeParabens)

def setup(shigo):
    shigo.add_cog(Owner(shigo))