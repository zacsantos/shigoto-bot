from imports.dis import intents, commands, ExtensionFailed, Status, Activity, ActivityType
from imports.utils import log, os, warnings

warnings.filterwarnings("ignore")
shigo=commands.Bot(command_prefix='$~~$', intents=intents, help_command=None, owner_id=347498475031756802)
token = "TOKEN"
try:
	for f in os.listdir("./cogs"):
		if f.endswith(".py"):
			if f.startswith("Paginator") and token != "TOKENTest":
				continue
			shigo.load_extension("cogs." + f[:-3], store=False)

	@shigo.event
	async def on_ready():
		log.LOGGER.info("Ready!")
		await shigo.change_presence(status=Status.idle, activity=Activity(name=f"{shigo.get_guild(722756633914245131).name}", type=ActivityType.listening))	
		# await shigo.change_presence(status=Status.idle, activity=Activity(name=f"{shigo.get_guild(877605197583626260).name}", type=ActivityType.listening))

	shigo.run(os.getenv(token))
except ExtensionFailed as e:
	log.LOGGER.error(f"{e}")
	log.LOGGER.info("Goodbye...")