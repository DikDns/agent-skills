import http.client
import json
import os
import re


def discord_config():
    token = os.environ.get("DISCORD_TOKEN", "")
    if not token or not token.isascii() or not token.isprintable() or " " in token:
        raise SystemExit("Set DISCORD_TOKEN to your Discord user token.")

    forum_id = os.environ.get("DISCORD_FORUM_CHANNEL_ID", "")
    if not re.fullmatch(r"[0-9]+", forum_id):
        raise SystemExit("Set DISCORD_FORUM_CHANNEL_ID to the Forum channel ID.")
    return token, forum_id


def request_json(token, method, path, payload=None):
    connection = http.client.HTTPSConnection("discord.com", timeout=15)
    try:
        connection.request(
            method,
            f"/api/v10{path}",
            body=json.dumps(payload) if payload is not None else None,
            headers={"Authorization": token, "Content-Type": "application/json"},
        )
        response = connection.getresponse()
        if not 200 <= response.status < 300:
            raise SystemExit(f"Discord returned HTTP {response.status}.")
        return json.loads(response.read())
    except (OSError, http.client.HTTPException, ValueError):
        raise SystemExit("Could not confirm the Discord request. Check the Forum before retrying a write.") from None
    finally:
        connection.close()
