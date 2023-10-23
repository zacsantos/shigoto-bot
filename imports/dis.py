from discord import Intents, Activity, Object, Option, OptionChoice, ActivityType, Status, User, File, InputTextStyle, Embed, EmbedField, SelectOption, SlashCommandGroup, ButtonStyle, Member, Permissions
from discord.errors import ExtensionFailed, Forbidden, HTTPException
from discord.ext import commands, tasks, pages
from discord.ui import Button, View, Select, button, Modal, InputText, select
from typing import List, Union
from datetime import datetime

intents=Intents.all()

def build_embed(
        embed:Embed = None,
        title:str = None, 
        description:str = Embed.Empty, 
        color:int = 0xbb0fff, 
        footer:str = None,
        footerIcon:str = None,
        url:str = Embed.Empty,
        timestamp:datetime = None,
        thumbnailUrl:str = None, imageUrl:str = None,
        fields:List[List[Union[str, str, bool]]] = None
    ):

    if embed and title:
        embed.title = title

    if embed and description != Embed.Empty:
        embed.title = description

    if embed and color != 0x9859C8:
        embed.color = color

    if embed and timestamp:
        embed.timestamp = timestamp

    if embed and url != Embed.Empty:
        embed.url = url

    fieldsList = []
    if fields:
        for field in fields:
            fieldsList.append(
                EmbedField(
                    name=field[0], 
                    value=field[1], 
                    inline=field[2]
                )
            )

    if not embed:
        embed = Embed(
            title=title,
            description=description,
            color=color,
            url=url,
            timestamp=timestamp,
            fields=fieldsList
        )
    elif embed and fields:
        for field in fields:
            embed.append_field(
                EmbedField(
                    name=field[0], 
                    value=field[1], 
                    inline=field[2]
                )
            )

    if footer and footerIcon:
        embed.set_footer(text=footer, icon_url=footerIcon)
    if footer and not footerIcon:
        embed.set_footer(text=footer)
    if thumbnailUrl:
        embed.set_thumbnail(url=thumbnailUrl)
    if imageUrl:
        embed.set_image(url=imageUrl)

    return embed
