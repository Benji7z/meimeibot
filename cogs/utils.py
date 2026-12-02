
import asyncio
import subprocess as sp
import time

import yt_dlp
import guild_config
import guild_config

def isBlocked(author):
    if author.guild is None:
        return False

    exempt_roles = guild_config.get_configured_roles(author.guild, "exempt_role")
    return any(role in author.roles for role in exempt_roles)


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
