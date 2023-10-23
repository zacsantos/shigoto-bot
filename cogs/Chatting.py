from imports.dis import commands, View, Modal, InputText, InputTextStyle, select, SelectOption, File, button, build_embed 
from imports.utils import dump, dumps, io, load

class MotivoNegacao(Modal):
    def __init__(self, usuario, sugestao, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.usuario = usuario
        self.sugestao = sugestao
        self.add_item(InputText(label="Motivo:", style=InputTextStyle.short))

    async def callback(self, interaction):
        await interaction.response.defer()
        embed = build_embed(
            title="❌ | Sugestão negada... ",
            description=f"Sugestão: {self.sugestao}\nMotivo:{self.children[0].value}"
        )
        await self.usuario.send(embed=embed)
        await interaction.delete_original_response()

class ViewTreino(View):
    def __init__(self, shigo, arquivo, sugestao, usuario, owner):
        super().__init__(timeout=None)
        self.shigo = shigo
        self.arquivo = arquivo
        self.sugestao = sugestao
        self.usuario = usuario
        self.owner = owner

    @button(label="Aceitar ✅")
    async def accept_button_callback(self, button, interaction):
        with open('json/conversacao.json', 'r', encoding='utf-8') as f:
            conversas = load(f)

        antigo = conversas
        antigo = dumps(antigo, ensure_ascii=False)
        antigo = io.StringIO(antigo)

        for categoria in self.arquivo:
            categoria = categoria.lower()
            if type(conversas[categoria]) == dict:
                for dialogo in self.arquivo[categoria]:
                    try:
                        conversas[categoria][dialogo].append(self.arquivo[categoria][dialogo])
                    except Exception:
                        conversas[categoria][dialogo] = [self.arquivo[categoria][dialogo]]
            else:
                conversas[categoria].append(self.arquivo[categoria])

        salvarNew = conversas
        conversas = dumps(conversas, ensure_ascii=False)
        conversas = io.StringIO(conversas)

        new = File(filename="conversacao.json", fp=conversas)
        old = File(filename="conversacao-old.json", fp=antigo)

        await interaction.response.edit_message(
            files=[old, new], 
            content=f"Conversacao.json salvo! Atualize em local para futuros commits!\nSugestão enviada por {self.usuario.mention}", 
            view=None
        )

        with open('json/conversacao.json', 'w', encoding='utf-8') as f:
            dump(salvarNew, f, ensure_ascii=False)

        embed = build_embed(
            title="✅ | Sugestão aprovada! ",
            description=f"Sugestão: {self.sugestao}",
            footer="😊 Obrigada pela colaboração!"
        )
        await self.usuario.send(embed=embed)

        try:
            self.shigo.reload_extension("cogs.Events")
        except Exception:
            embed = build_embed(
                title="🔁 | Faça reload em eventos... ",
                description="~~reload Events"
            )
            await self.owner.send(embed=embed)

    @button(label="Negar ❌")
    async def refuse_button_callback(self, button, interaction):
        await interaction.response.send_modal(MotivoNegacao(usuario=self.usuario, sugestao=self.sugestao, title="Sugestão negada ❌"))

class TreinarModal(Modal):
    def __init__(self, shigo, categoria, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.shigo = shigo
        self.categoria = str(categoria)
        if self.categoria in ["conversar", "perguntar"]:
            self.add_item(InputText(label=f"O que você vai {'falar' if categoria == 'conversar' else 'perguntar'}", placeholder="Se for algo geral procure colocar palavras chaves! Ex: amor"))
        self.add_item(InputText(label="O que você espera como resposta?", placeholder="Adicione um @ nos lugares que você deseja ser mencionado", style=InputTextStyle.long))

    async def callback(self, interaction):
        await interaction.response.edit_message(content="Treino enviado para análise", view=None)
        # await interaction.response.defer()
        treino = {}
        dialogo = False
        
        if self.categoria == "conversar" or self.categoria == "perguntar":
            dialogo = str(self.children[0].value).lower()
            resposta = str(self.children[1].value)
        else:
            resposta = str(self.children[0].value)
            
        salvarSugestao = f"{dialogo if dialogo else self.categoria} : {resposta}"
        
        i=0
        resposta = resposta.split("@")
        for arg in resposta:
            resposta[i] = arg.strip()

        if dialogo:
            treino[self.categoria] = {dialogo : resposta}
        else:
            treino[self.categoria] = resposta
        
        salveTreino = treino
        treino = dumps(treino, ensure_ascii=False)
        treino = io.StringIO(treino)
        owner = await self.shigo.fetch_user(self.shigo.owner_id)
        arquivoTreino = File(filename="conversacao.json", fp=treino)
        await owner.send(file=arquivoTreino, content=f"Sugestão enviada por {interaction.user.mention}", view=ViewTreino(self.shigo, salveTreino, salvarSugestao, interaction.user, owner))

class Dropdowns(View):
    def __init__(self, shigo):
        super().__init__(timeout=45)
        self.shigo = shigo

    @select( # the decorator that lets you specify the properties of the select menu
        placeholder = "Escolha a categoria do treinamento", # the placeholder text that will be displayed if nothing is selected
        min_values = 1, # the minimum number of values that must be selected by the users
        max_values = 1, # the maximum number of values that can be selected by the users
        options = [ # the list of options from which users can choose, a required field
            SelectOption(
                label="Cumprimentar",
                description="Quando marcar a shigoto e cumprimentá-la"
            ),
            SelectOption(
                label="Despedir",
                description="Quando marcar a shigoto e estiver se despedindo dela"
            ),
            SelectOption(
                label="Conversar",
                description="O que você vai falar marcando a shigoto e a resposta desejada"
            ),
            SelectOption(
                label="Perguntar",
                description="O que você vai perguntar marcando a shigoto e a resposta desejada"
            )
        ]
    )
    async def select_callback(self, select, interaction): # the function called when the user is done selecting options
        await interaction.response.send_modal(TreinarModal(shigo=self.shigo, categoria=select.values[0].lower(), title=f"Treine a shigoto em {select.values[0].lower()}! 😊"))

class Chatting(commands.Cog):
    def __init__(self, shigo):
        self.shigo = shigo

    @commands.slash_command(name="treinar", description="converse com a shigo", usage="/treinar")
    async def treinar(self, ctx):
        await ctx.respond(view=Dropdowns(self.shigo), ephemeral=True)

def setup(shigo):
    shigo.add_cog(Chatting(shigo))