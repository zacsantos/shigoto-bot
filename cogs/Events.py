from imports.date import datetime, timedelta, time, timezone
from imports.dis import commands, tasks, Forbidden
from imports.utils import db, load, log, random, nlp, re, unicodedata, string

timeList = []
for h in range(0, 23, 7):
    timeList.append(time(hour=h))

class Events(commands.Cog):
    def __init__(self, shigo):
        self.shigo = shigo
        self.cd = datetime.now()
        self.jokecd = datetime.now()
        self.general = None
        self.list = []
        self.cumprimentar = ["oi", "olá", "oi shigo", "e aí", "eai"]
        self.despedir = ["tchau", "até logo", "até mais", "valeu", "adeus"]
        self.charValido = string.ascii_letters
        self.updateLogger.start()
        # self.send_message.start()
        self.send_birthday.start()
        with open('json/reactions.json', 'r', encoding="utf-8") as rh:
            self.reactions = load(rh)
        with open('json/falas.json', 'r', encoding="utf-8") as r2:
            self.falas = load(r2)
        with open('json/respostas.json', 'r', encoding="utf-8") as r3:
            self.respostas = load(r3)
        with open('json/conversacao.json', 'r', encoding="utf-8") as r4:
            self.conversas = load(r4)
    @commands.Cog.listener()
    async def on_ready(self):
        log.LOGGER.info("Events Loaded & Ready!")
    
    @commands.Cog.listener()
    async def on_message(self, message):
        condition1 = str(message.channel.type) == "private"
        condition2 = message.author == self.shigo.user
        condition3 = message.author.bot
        condition4 = message.content.find('@everyone') != -1
        finalCondition = condition1 or condition2 or condition3 or condition4
        
        if finalCondition:
            return
        
        # if await self.joke(message=message):
        #     self.jokecd = datetime.now() + timedelta(hours=1)
        #     return

        if self.shigo.user.mentioned_in(message):    
            await self.conversar(message=message)
        
        userCollection = db['users']
        user = userCollection.find_one({"_id": message.author.id})

        if not user:
            user = await self.update_user_data(userCollection, message.author)
        try:
            if user['banned']:
                await message.add_reaction("<:pau_no_seu_cu:722793658058801222>")
            else:
                await self.responses(message)
        except Exception as e:
            if isinstance(e, Forbidden):
                log.LOGGER.debug(str(message.author.id) + " blocked the bot...")
            else:
                log.LOGGER.error(e)

    @tasks.loop(time=timeList)
    async def send_message(self):
        while True:
            fala = random.choice(list(self.falas))
            if fala not in self.list:
                self.list.append(fala)
                if len(self.list) > 3:
                    del self.list[0]
                await self.speak(word=fala)
                break
    
    @tasks.loop(time=time(3, 0, tzinfo=timezone.utc))
    async def updateLogger(self):
        log.generateLoggerFile()

    @commands.Cog.listener()
    async def on_command_error(self, ctx, error):
        log.LOGGER.error(error, exc_info=True)

    @tasks.loop(time=time(3, 0, tzinfo=timezone.utc))
    async def send_birthday(self):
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
            except:
                self.general = await self.shigo.fetch_channel(838921616825909268)
                await self.general.send(textoDeParabens)

    async def joke(self, message):
        if datetime.now() <= self.jokecd:
            return
            
        msg = message.content.lower()
        msg = msg.strip()

        if msg.endswith(" ata") or msg.endswith(" ta"):
            await message.reply("rantula")
            return True
        if msg.endswith("han") or msg.endswith("hã") or msg.endswith("han?") or msg.endswith("hã?"):
            await message.reply("burger")
            return True
        
        msg = msg.replace(" ", "")
        msg = unicodedata.normalize("NFD", msg).encode("ascii", "ignore").decode("utf-8")
        texto_final = "".join(c for c in msg if c in self.charValido)
        msg = texto_final
        saida=""
        for i, letra in enumerate(msg):
            if i == 0 or letra != msg[i-1]:
                saida += letra
        msg = saida
        
        if msg.endswith("que"):
            await message.reply("ijo")
            return True
        
        return False

    async def conversar(self, message):
        msg=False
        for user in message.mentions:
            # Obtém o objeto Member correspondente à menção
            member = message.guild.get_member(user.id)
            # Substitui a menção pelo nome de usuário
            msg = message.content.replace(user.mention, member.name)
            msg = msg.lower()
        if not msg:
            msg = message.content.lower()

        doc = nlp(msg)

        response=False
        
        cat = 'perguntar' if '?' in msg else 'conversar'
        for token in doc:
            if token.text in self.cumprimentar or token.text in self.despedir:
                continue
            if len(token.text) >= 2 and token.text.lower().isalpha():
                if token.text in list(self.conversas[cat].keys()):
                    response = random.choice(self.conversas[cat][token.text])
                else:
                    for key in self.conversas[cat]:
                        if token.text in key:
                            response = random.choice(self.conversas[cat][key])
        
        for token in doc:
            if any(token.text in self.cumprimentar for token in doc) and not response:
                response = random.choice(self.conversas["cumprimentar"])

            elif any(token.text in self.despedir for token in doc) and not response:
                response = random.choice(self.conversas["despedir"])
            
        if type(response) == list:
            resposta=""
            for args in response:
                resposta+=f"{args} @ "
            resposta = resposta[:-3]
            response = resposta.replace('@', message.author.mention)

        if not response:
            await message.add_reaction("🤔")
            return
        
        await message.reply(response)
        return

    async def update_user_data(self, userCollection, user):
        userCollection.insert_one({
            "_id": user.id,
            "experience": 0,
            "level": 1,
            "balance": 10,
            "perswage": 5,
            "pickaxes": 20,
            "wallet": {},
            "banned": False,
            "lvlcd": datetime.now().strftime("%Y, %m, %d, %H, %M, %S"),
            "daily": datetime.now().strftime("%Y, %m, %d, %H, %M, %S"),
            "seemore": {
                'intervals': False,
                'names': False,
                'prices': True,
                'percentages': {'enabled':True, 'timestamp': 1}
            },
            "birthday": None
        })
        return userCollection.find_one({"_id": user.id})

    async def speak(self, word):
        if datetime.now() > self.cd:
            try:
                await self.general.send(self.falas[word])
            except:
                self.general = await self.shigo.fetch_channel(838921616825909268)
                await self.general.send(self.falas[word])
            self.cd = datetime.now() + timedelta(hours=7)

    async def responses(self, message):
        for word in self.reactions:
            if word in message.content:
                for reaction in self.reactions[word]:
                    await message.add_reaction(reaction)
                break
    
    # if datetime.now() > self.cd:     
    #     conteudo = message.content.lower()   
    #     for word in self.respostas:
    #         if word in conteudo:
    #             fala = f"{self.respostas[word][0]}{message.author.name}{self.respostas[word][1]}"
    #             await message.channel.send(fala)
    #             self.cd = datetime.now() + timedelta(seconds=5)
    #             break
                    
def setup(shigo):
    shigo.add_cog(Events(shigo))
        
        