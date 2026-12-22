import json
import os
import re
import sys

from discord_api import discord_config, request_json


def main():
    token, forum_id = discord_config()
    tag_id = os.environ.get("DISCORD_FORUM_TAG_ID", "")
    if tag_id and not re.fullmatch(r"[0-9]+", tag_id):
        raise SystemExit("DISCORD_FORUM_TAG_ID must be a Discord tag ID.")

    try:
        pr = json.load(sys.stdin)
        state, title, url = pr["state"], pr["title"].strip(), pr["url"]
    except (ValueError, KeyError, TypeError, AttributeError):
        raise SystemExit("Expected PR JSON from gh pr view --json state,title,url.") from None
    if state != "OPEN":
        raise SystemExit("The PR must be open.")
    if not title or not isinstance(url, str) or not url.startswith("https://"):
        raise SystemExit("The PR must have a title and an HTTPS URL.")

    payload = {
        "name": title[:100],
        "message": {"content": url, "allowed_mentions": {"parse": []}},
    }
    if tag_id:
        payload["applied_tags"] = [tag_id]

    thread = request_json(token, "POST", f"/channels/{forum_id}/threads?use_nested_fields=true", payload)

    if not isinstance(thread, dict) or not thread.get("id"):
        raise SystemExit("Discord returned no thread ID. Check the Forum before retrying.")
    if thread.get("guild_id"):
        print(f"https://discord.com/channels/{thread['guild_id']}/{thread['id']}")
    else:
        print(thread["id"])


if __name__ == "__main__":
    main()
