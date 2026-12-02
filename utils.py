import asyncio
import subprocess as sp
import time

import yt_dlp


import guild_config

def isBlocked(author):
    exempt_ids = set(guild_config.get_guild_config(author.guild.id)["exempt_role"])
    return any(role.id in exempt_ids for role in author.roles)


async def get_video_title(url):
    options = {
        "quiet": True
    }

    def extract():
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=False)
            return info["title"]

    return await asyncio.to_thread(extract)

# If you have a rasperry pi you can use this feature, otherwise you can't
"""
def temperature_monitor():
    while True:
        try:
            result = sp.check_output(
                ["vcgencmd", "measure_temp"]
            ).decode()

            temp = float(result.split("=")[1].split("'")[0])
            print(f"Temperature: {temp}°C")

            if temp >= 65:
                sp.run(["sudo", "systemctl", "poweroff"])
                break

        except Exception as e:
            print(f"Temperature monitor error: {e}")

        time.sleep(30)
"""
