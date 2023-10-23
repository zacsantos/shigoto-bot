from imports.dis import View, button, build_embed, ButtonStyle, HTTPException
from imports.date import timedelta

class Punish(View):
    def __init__(self, ctx, embed, embed_to_user, user, action:int, 
                 reason:str=None, delete_msgs:int=None, timeout_duration:timedelta=None, keys = { 0: "banned", 1: "kicked", 2: "timeouted"}):
        super().__init__(timeout=10)
        self.ctx = ctx
        self.embed = embed
        self.embed_to_user = embed_to_user
        self.delete_msgs = delete_msgs
        self.user = user
        self.action = action
        self.keyWord = keys.get(action)
        self.reason = reason
        self.timeoutDur = timeout_duration
        self.error = build_embed(
            title="Something went right. But something also went wrong...",
            description=f"{user.mention} is not among us anymore??? Consider it as done \🤓"
        )
        self.error_50013 = build_embed(
            title="Something is not right...",
            description="Lacking permissions to perform this command \😥"
        )

    @button(label="Yes", emoji="✅")
    async def crypto_callback(self, button, interaction):
        self.disable_all_items()
        button.style=ButtonStyle.success
        self.embed = build_embed(
            title=f"{self.user} was {self.keyWord} successfully!", 
            description=f"Reason: ```{self.reason if self.reason is not None else 'No reason was given'}```"
        )
        
        try:
            if self.action == 0:
                await self.user.ban(
                    delete_message_seconds=self.delete_msgs,
                    reason=self.reason
                )
            elif self.action == 1:
                await self.user.kick(
                    reason=self.reason
                )
            elif self.action == 2:
                await self.user.timeout_for(
                    duration=self.timeoutDur,
                    reason=self.reason
                )
            await self.user.send(embed=self.embed_to_user)
        except HTTPException as e:
            if e.code != 50007:
                button.style=ButtonStyle.danger
                self.embed = self.error
            if e.code == 50013:
                self.embed = self.error_50013
        
        await interaction.response.edit_message(embed=self.embed, view=self)
        
    @button(label="No", emoji="❌")
    async def beppo_callback(self, button, interaction):
        button.style=ButtonStyle.danger
        self.disable_all_items()
        await interaction.response.edit_message(embed=self.embed, view=self)

    async def on_timeout(self):
        self.disable_all_items()
        await self.interaction.edit(view=self)
    
    async def interaction_check(self, interaction) -> bool:
        if interaction.user != self.ctx.author:
            return False
        return True