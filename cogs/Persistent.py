from imports.dis import commands, View, ButtonStyle, button

class PersistentView(View):
    def __init__(self, message):
        super().__init__(timeout=None)

    @button(
        label="Get buttons 🔁",
        custom_id=f"persistent_view:get_buttons",
    )
    async def green(self, button, interaction):
        pass

class Hi(View):
    def __init__(self):
        super().__init__(timeout=None)

    @button(label="hi")
    async def accept_button_callback(self, button, interaction):
        await interaction.response.send_message("hi")

class Persistent(commands.Cog):
    def __init__(self, shigo):
        self.shigo = shigo

    @commands.slash_command(name="hi", description="hi", usage="/hi")
    async def hi(self, ctx):
        await ctx.respond(view=Hi())

def setup(shigo):
    shigo.add_cog(Persistent(shigo))