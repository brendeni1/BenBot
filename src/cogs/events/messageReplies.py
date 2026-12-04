import discord
import random
import re
import sys
from discord.ext import commands

from src.classes import *
from src.errors import *
from src import constants

SINGLETON_REPLIES = {
    r"\bwe\b": ['"we" 🥀', "https://share.brendenian.net/raw/dbyjgfhe.gif"],
    r"(\bi guess bro\b)|(\bigb\b)": [
        "https://share.brendenian.net/raw/dbyjgfhe.gif",
    ],
    r"\b(soft hands)|(blue collar)\b": [
        "https://share.brendenian.net/raw/cfp1ao8r.gif"
    ],
    r"((a|i)(llah))|(\bhabibi\b)": ["https://share.brendenian.net/raw/bvk0dwna.png"],
    r"(unemploy(ed|ment))": ["https://share.brendenian.net/raw/rzebgwmn.gif"],
    r"(\bemploy(ed|ment))": ["https://share.brendenian.net/raw/kjd8a4o3.gif"],
    r"hmm+": ["https://share.brendenian.net/raw/ucufsvit.gif"],
    r"(\b6|\bsix)(.*)(?=(7\b|seven\b))": [
        "https://share.brendenian.net/raw/etpwz8wr.png",
        "https://share.brendenian.net/raw/ff2mts2c.gif",
        "https://share.brendenian.net/raw/jd6loyte.gif",
        "https://share.brendenian.net/raw/jkoqru6o.gif",
    ],
    r"(\bcuddy\b)": [
        "https://share.brendenian.net/raw/2hkenbag.jpg",
        "https://share.brendenian.net/raw/itf0kcbz.png",
    ],
    r"(\bwilson\b)|(\bi too am in this episode\b)": [
        "https://share.brendenian.net/raw/qmd7ylej.jpg",
        "https://share.brendenian.net/raw/gkgybi8o.jpg",
    ],
    r"(\bforeman\b)|(\bvexes\b)": [
        "https://share.brendenian.net/raw/e8b0syfl.png",
        "https://share.brendenian.net/raw/pxwlpeqf.png",
    ],
    r"\bhouse\b": [
        "https://share.brendenian.net/raw/ntv3hf4i.jpg",
        "https://share.brendenian.net/raw/a4e4rdvi.jpg",
        "https://share.brendenian.net/raw/eadhemsz.gif",
        "https://share.brendenian.net/raw/boarxqff.jpg",
        "https://share.brendenian.net/raw/wzjtadqq.jpg",
    ],
    r"\blego man\b": [
        "https://share.brendenian.net/raw/jeyr8ysh.gif",
    ],
    r"\b(tory)|(mckay)\b": [
        "https://share.brendenian.net/raw/cliznyth.png",
        "https://share.brendenian.net/raw/61AXf5.png",
        "https://share.brendenian.net/raw/H8v1zH.png",
        "https://share.brendenian.net/raw/eJY-DX.png",
        "https://share.brendenian.net/raw/_duMOS.png",
        "https://share.brendenian.net/raw/oRYjp_.png",
        """
        Do you want a Deputy Mayor with a proven record of business success and strong decision-making?

Do you want a Deputy Mayor experienced in budgeting multiple projects responsibly?

Do you want a Deputy Mayor committed to transparent and fair tendering for all jobs?

Do you want a Deputy Mayor with an established track record of leadership and community results?
        """,
    ],
}


class SingletonRepliesCog(commands.Cog):
    ISCOG = True

    def __init__(self, bot):
        self.bot: discord.Bot = bot

        self.description = "Fun replies to single message events that match regexs."

    @commands.Cog.listener()
    async def on_message(self, msg: discord.Message):
        if msg.content and self.bot.user.id != msg.author.id:
            concatenatedReply = ""

            for regexStr, replyStrs in SINGLETON_REPLIES.items():
                if re.findall(
                    pattern=regexStr, string=msg.content, flags=re.IGNORECASE
                ):
                    chosenReply = random.choice(replyStrs)

                    concatenatedReply += chosenReply + "\n"

            if concatenatedReply:
                await msg.reply(content=concatenatedReply)


class CommandRoleCatcher(commands.Cog):
    ISCOG = True

    def __init__(self, bot):
        self.bot: discord.Bot = bot

        self.description = "Replies to people when a command is restricted."

    @commands.Cog.listener()
    async def on_application_command_error(
        self, ctx: discord.ApplicationContext, e: discord.DiscordException
    ):
        if isinstance(e, CommandUnderConstruction):
            reply = constants.UNDER_CONSTRUCTION_EMBED

            await reply.send(ctx)
        elif isinstance(e, CommandOwnerOnly):
            reply = constants.OWNER_ONLY_EMBED

            await reply.send(ctx)
        else:
            raise e


def setup(bot):
    currentFile = sys.modules[__name__]

    for name in dir(currentFile):
        obj = getattr(currentFile, name)

        if isinstance(obj, type) and obj.__module__ == currentFile.__name__:
            if obj.ISCOG:
                bot.add_cog(obj(bot))
