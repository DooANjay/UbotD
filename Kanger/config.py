import os

def get_list_int(env_name, default=""):
    val = os.getenv(env_name, default)
    return [int(x.strip()) for x in val.split(",") if x.strip()]

DEVS = get_list_int("DEVS")
DEVICE_MODEL = os.getenv("DEVICE_MODEL", "Kanger Assistant")

API_ID = int(os.getenv("API_ID", "0"))
API_HASH = os.getenv("API_HASH", "")
BOT_TOKEN = os.getenv("BOT_TOKEN", "")

OWNER_ID = int(os.getenv("OWNER_ID", "0"))
USER_ID = int(os.getenv("USER_ID", str(OWNER_ID)))

DUMP_LOGS = int(os.getenv("DUMP_LOGS", "0"))
LOGS_MAKER_UBOT = int(os.getenv("LOGS_MAKER_UBOT", "0"))
SUPPORT_GROUP = int(os.getenv("SUPPORT_GROUP", "0"))

BLACKLIST_CHAT = get_list_int("BLACKLIST_CHAT")
RMBG_API = os.getenv("RMBG_API", "")

COMMAND = os.getenv("COMMAND", ". ! ? : ;")
PREFIX = COMMAND.split()

MONGO_URL = os.getenv("MONGO_URL", "")
