
import re
from RegularHandler import RegularHandler, RegularsHandlers



RH = RegularsHandlers()

@RH.createRegHandler(
    regular=".*",
    priority=100,
    stopOthers=False
    )
def log(match: re.Match):
    print(f"LOG: {match.string}")

@RH.createRegHandler(
    regular="/ban (?P<user>\w+) (?P<time>\d+[smhd])",
    priority=10,
    stopOthers=True
    )
def ban(match: re.Match):
    user = match.group("user")
    time = match.group("time")
    print(f"BAN: {user} for {time}")

RH.Handle("/ban Igor 200d")
RH.Handle("Logging something")