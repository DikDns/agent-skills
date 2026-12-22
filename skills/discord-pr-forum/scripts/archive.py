import argparse
import json
import os
import re
import subprocess

from discord_api import discord_config, request_json


def main():
    parser = argparse.ArgumentParser(description="Archive a Discord Forum thread when its GitHub PR is merged.")
    parser.add_argument("thread_id")
    parser.add_argument("--apply", action="store_true", help="Archive if merged. Defaults to checking only.")
    args = parser.parse_args()
    thread_id = args.thread_id
    if not re.fullmatch(r"[0-9]+", thread_id):
        parser.error("thread_id must be a Discord thread ID")

    token, forum_id = discord_config()
    path = f"/channels/{thread_id}"
    thread = request_json(token, "GET", path)
    if thread.get("parent_id") != forum_id or thread.get("type") != 11:
        raise SystemExit("The thread must belong to the configured Discord Forum.")
    archived = thread.get("thread_metadata", {}).get("archived")
    if archived is True:
        print(f"Thread {thread_id} is already archived.")
        return
    if archived is not False:
        raise SystemExit("Discord did not return the thread's archive status.")

    # Discord rejects single-message lookups with a user token.
    messages = request_json(token, "GET", f"{path}/messages?around={thread_id}&limit=1")
    starter = next((message for message in messages if message.get("id") == thread_id), None)
    if starter is None:
        raise SystemExit("Could not find the Forum starter message.")
    links = set(re.findall(
        r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+/pull/[0-9]+(?![A-Za-z0-9_/.-])",
        starter.get("content", ""),
    ))
    if len(links) != 1:
        raise SystemExit("The starter message must contain exactly one GitHub PR link.")

    url = links.pop()
    env = dict(os.environ)
    env.pop("DISCORD_TOKEN", None)
    try:
        result = subprocess.run(
            ["gh", "pr", "view", url, "--json", "state"],
            env=env, capture_output=True, text=True, check=True, timeout=20,
        )
        state = json.loads(result.stdout)["state"]
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError):
        raise SystemExit("Could not verify the PR state with gh.") from None
    if state != "MERGED" or not args.apply:
        print(f"PR is {state}. Thread {thread_id} is active.")
        return

    updated = request_json(token, "PATCH", path, {"archived": True})
    if updated.get("thread_metadata", {}).get("archived") is not True:
        raise SystemExit("Discord did not confirm the archive. Check the Forum before retrying.")
    print(f"Archived thread {thread_id}. Its PR is merged.")


if __name__ == "__main__":
    main()
