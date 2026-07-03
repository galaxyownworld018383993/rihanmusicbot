import asyncio
import importlib
import time

from pyrogram import idle
from pyrogram.errors import FloodWait
from pytgcalls.exceptions import NoActiveGroupCall

import config
from RihanMusic import LOGGER, app, userbot
from RihanMusic.core.call import Loy
from RihanMusic.misc import sudo
from RihanMusic.plugins import ALL_MODULES
from RihanMusic.utils.database import get_banned_users, get_gbanned
from config import BANNED_USERS


async def init():
    if (
        not config.STRING1
        and not config.STRING2
        and not config.STRING3
        and not config.STRING4
        and not config.STRING5
    ):
        LOGGER(__name__).error("Assistant client variables not defined, exiting...")
        exit()
    await sudo()
    try:
        users = await get_gbanned()
        for user_id in users:
            BANNED_USERS.add(user_id)
        users = await get_banned_users()
        for user_id in users:
            BANNED_USERS.add(user_id)
    except:
        pass
    try:
        await app.start()
    except FloodWait as e:
        LOGGER(__name__).warning(f"FloodWait: Waiting {e.value} seconds before retrying...")
        time.sleep(e.value + 5)
        await app.start()
    for all_module in ALL_MODULES:
        importlib.import_module("RihanMusic.plugins" + all_module)
    LOGGER("RihanMusic.plugins").info("Successfully Imported Modules...")
    await userbot.start()
    await Loy.start()
    try:
        await Loy.stream_call("https://te.legra.ph/file/29f784eb49d230ab62e9e.mp4")
    except NoActiveGroupCall:
        LOGGER("RihanMusic").warning(
            "No active group call in log group, continuing anyway..."
        )
    except:
        pass
    await Loy.decorators()
    LOGGER("RihanMusic").info("RihanMusicBot Started Successfully!")
    await idle()
    await app.stop()
    await userbot.stop()
    LOGGER("RihanMusic").info("Stopping Rihan Music Bot...")


if __name__ == "__main__":
    asyncio.get_event_loop().run_until_complete(init())
