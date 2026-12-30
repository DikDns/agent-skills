# ClickUp Chat

## Read commands

| Command | What it returns |
| --- | --- |
| `cup chat channels [--all] [--type type]` | List chat channels |
| `cup chat channel <id>` | Show channel details |
| `cup chat messages <channelId> [--limit n]` | List messages in a channel |
| `cup chat members <channelId>` | List channel members |
| `cup chat followers <channelId>` | List channel followers |
| `cup chat replies <messageId>` | List replies on a message |
| `cup chat reactions <messageId>` | List reactions on a message |

## Write commands

| Command | What it does |
| --- | --- |
| `cup chat send <channelId> -m <text> [--post --title t]` | Send a message or post to a channel |
| `cup chat reply <messageId> -m <text>` | Reply to a message |
| `cup chat react <messageId> --emoji <name>` | Add an emoji reaction |
| `cup chat unreact <messageId> --emoji <name>` | Remove an emoji reaction |
| `cup chat channel-create <name> [--private] [--topic t]` | Create a chat channel |
| `cup chat dm <userIds...>` | Create or open a direct message |
| `cup chat channel-update <id> [--name n] [--topic t]` | Update channel name or topic |
| `cup chat channel-delete <id> [--confirm]` | Delete a channel (**DESTRUCTIVE**) |
| `cup chat message-update <messageId> -m <text>` | Edit a message |
| `cup chat message-delete <messageId> [--confirm]` | Delete a message (**DESTRUCTIVE**) |

Always confirm the channel or message ID with the user before running `chat channel-delete` or `chat message-delete`.
