
"""Per-server configuration.

Each guild gets its own entry in guild_config.json.
"""

import json
from pathlib import Path

_PATH = Path(__file__).resolve().with_name("guild_config.json")

_DEFAULTS = {
    "ticket_roles": [],
    "staff_roles": [],
    "ticket_log_channel": None,
    "muted_role": [],
    "member_role": [],
    "log_channel": None,
    "ai_role": [],
    "exempt_role": [],
    "debater_role": [],
    "debate_channel": None,
    "heretic_role": [],
}


def _load():
    if not _PATH.exists():
        return {}

    with _PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def _save(data):
    with _PATH.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def get_guild_config(guild_id):
    data = _load()

    guild_data = dict(_DEFAULTS)
    guild_data.update(data.get(str(guild_id), {}))

    return guild_data


def _update(guild_id, **changes):
    data = _load()
    key = str(guild_id)

    guild_data = dict(_DEFAULTS)
    guild_data.update(data.get(key, {}))
    guild_data.update(changes)

    data[key] = guild_data
    _save(data)


def get_configured_roles(guild, key):
    role_ids = get_guild_config(guild.id).get(key, [])

    if not isinstance(role_ids, list):
        return []

    return [
        role
        for rid in role_ids
        if (role := guild.get_role(int(rid))) is not None
    ]


def set_ticket_roles(guild_id, role_ids):
    _update(guild_id, ticket_roles=list(role_ids))


def set_staff_roles(guild_id, role_ids):
    _update(guild_id, staff_roles=list(role_ids))


def set_ticket_log_channel(guild_id, channel_id):
    _update(guild_id, ticket_log_channel=channel_id)


def set_log_channel(guild_id, channel_id):
    _update(guild_id, log_channel=channel_id)


def set_debate_channel(guild_id, channel_id):
    _update(guild_id, debate_channel=channel_id)


def set_muted_role(guild_id, role_ids):
    _update(guild_id, muted_role=list(role_ids))


def set_member_role(guild_id, role_ids):
    _update(guild_id, member_role=list(role_ids))


def set_ai_role(guild_id, role_ids):
    _update(guild_id, ai_role=list(role_ids))


def set_exempt_role(guild_id, role_ids):
    _update(guild_id, exempt_role=list(role_ids))


def set_debater_role(guild_id, role_ids):
    _update(guild_id, debater_role=list(role_ids))

def set_heretic_role(guild_id, role_ids):
    _update(guild_id, heretic_role=list(role_ids))
