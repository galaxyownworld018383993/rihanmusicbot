from RihanMusic.core.bot import Loy
from RihanMusic.core.dir import dirr
from RihanMusic.core.git import git
from RihanMusic.core.userbot import Userbot
from RihanMusic.misc import dbb, heroku

from .logging import LOGGER

dirr()
git()
dbb()
heroku()

app = Loy()
userbot = Userbot()


from .platforms import *

Apple = AppleAPI()
Carbon = CarbonAPI()
SoundCloud = SoundAPI()
Spotify = SpotifyAPI()
Resso = RessoAPI()
Telegram = TeleAPI()
YouTube = YouTubeAPI()
