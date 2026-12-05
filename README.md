# Shigoto Bot

[Português](#português) · [English](#english) · [Español](#español)

## Português

Shigoto foi um bot de Discord que fiz com carinho para interagir com amigos em um grupo. Ele nasceu para deixar as conversas mais divertidas e também ganhou algumas funções administrativas para ajudar no servidor.

O uso do bot foi descontinuado. O código é um registro desse projeto pessoal; o repositório só foi disponibilizado publicamente agora.

### O que ele fazia

- Respondia a mensagens e menções, com falas, reações e respostas próprias do grupo.
- Enviava mensagens de aniversário e permitia treinar algumas respostas.
- Oferecia comandos de moderação, como banimento, expulsão, timeout e limpeza de mensagens.
- Incluía comandos de utilidade, como lembretes, e ferramentas reservadas ao dono do bot.

### Sobre o código

O projeto foi escrito em Python com Pycord e usa MongoDB para alguns dados. Os comandos e eventos ficam em `cogs/`; as respostas usadas nas conversas ficam em `json/`. Há configurações e identificadores ligados ao servidor original, e as dependências refletem a época em que o bot era usado. Este repositório é mantido como arquivo do projeto, sem promessa de funcionamento ou manutenção nas versões atuais do Discord e das bibliotecas.

Credenciais locais devem ficar em um arquivo `.env`, que não faz parte do repositório.

## English

Shigoto was a Discord bot I made with care to interact with friends in a group. It started as a way to make our conversations more fun and later gained a few administrative features to help manage the server.

The bot is no longer in use. This code is a record of that personal project; the repository has only now been made public.

### What it did

- Replied to messages and mentions with phrases, reactions, and responses made for our group.
- Sent birthday messages and let people train some of its responses.
- Offered moderation commands for banning, kicking, timing out members, and clearing messages.
- Included utilities such as reminders and tools reserved for the bot owner.

### About the code

The project was written in Python with Pycord and uses MongoDB for some data. Commands and events live in `cogs/`, while conversation responses live in `json/`. Some settings and identifiers belong to the original server, and the dependencies reflect the time when the bot was in use. This repository is kept as an archive of the project, with no guarantee that it works with current versions of Discord or its libraries.

Local credentials belong in a `.env` file, which is not part of the repository.

## Español

Shigoto fue un bot de Discord que hice con cariño para interactuar con amigos en un grupo. Nació para hacer más divertidas nuestras conversaciones y después incorporó algunas funciones administrativas para ayudar a gestionar el servidor.

El bot ya no se utiliza. Este código conserva aquel proyecto personal; el repositorio se hizo público recién ahora.

### Qué hacía

- Respondía a mensajes y menciones con frases, reacciones y respuestas creadas para nuestro grupo.
- Enviaba mensajes de cumpleaños y permitía entrenar algunas de sus respuestas.
- Ofrecía comandos de moderación para banear, expulsar, silenciar temporalmente a miembros y borrar mensajes.
- Incluía utilidades como recordatorios y herramientas reservadas al dueño del bot.

### Sobre el código

El proyecto fue escrito en Python con Pycord y utiliza MongoDB para algunos datos. Los comandos y eventos están en `cogs/`, mientras que las respuestas de las conversaciones están en `json/`. Algunas configuraciones e identificadores pertenecen al servidor original, y las dependencias reflejan la época en que se utilizaba el bot. Este repositorio se conserva como archivo del proyecto, sin garantía de que funcione con las versiones actuales de Discord o de sus bibliotecas.

Las credenciales locales deben guardarse en un archivo `.env`, que no forma parte del repositorio.
