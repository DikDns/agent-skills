# Setup, auth, config, filters, and favorites

## Version check and install

Prerequisite: Node.js 22+.

Run `cup --version`. If older than 1.46.2, update and refresh the skill:

```bash
npm install -g @krodak/clickup-cli
# or via Homebrew:
brew tap krodak/tap && brew install clickup-cli

# Refresh skill text if needed:
cup skill                   # interactive agent picker
cup skill --path <file>     # install to a custom path
cup skill --print           # write skill to stdout
```

## API token and initialization

Create or copy a personal API token (`pk_...`) from `https://app.clickup.com/settings/apps`. Find the team/workspace ID in the ClickUp URL: `https://app.clickup.com/TEAM_ID/...`.

```bash
# Non-interactive (recommended for agents)
cup init --token pk_USER_TOKEN --team TEAM_ID

# Interactive (humans in a terminal)
cup init

# Environment variables (no config file needed)
export CU_API_TOKEN="pk_..."
export CU_TEAM_ID="12345678"

# Verify authentication and workspace
cup auth
```

## Profiles, config, and completions

Config lives at `~/.config/cup/config.json` with named profiles (`apiToken`, `teamId`, optional `sprintFolderId`). `CU_PROFILE` selects a profile and is overridden by `-p, --profile <name>`.

| Command | What it does |
| --- | --- |
| `cup auth` | Check authentication status (`--json` or `CU_OUTPUT=json` keeps auth errors as JSON on stdout) |
| `cup profile list [--json]` | List all profiles |
| `cup profile add <name>` | Add a new profile (interactive) |
| `cup profile remove <name>` | Remove a profile |
| `cup profile use <name>` | Set the default profile |
| `cup config get <key>` | Read a config value |
| `cup config set <key> <value>` | Set a config value (e.g., `sprintFolderId`) |
| `cup config path` | Print config file path |
| `cup completion <shell>` | Generate shell completions (`bash`, `zsh`, `fish`) |

```bash
cup profile add personal
cup profile list
cup profile use personal
cup tasks -p work
```

## Saved filters

Run `cup filter list` at the start of a session to discover saved workspace shortcuts.

| Command | What it does |
| --- | --- |
| `cup filter list [--json]` | List saved shortcuts with commands and descriptions |
| `cup filter run <name>` | Execute a saved shortcut |
| `cup filter save <name> <cmd> [args...] [-d desc]` | Save a command shortcut |
| `cup filter delete <name>` | Remove a shortcut |
| `cup filter show <name> [--json]` | Show a single shortcut's details |

```bash
cup filter save sprint-tasks tasks --status "in progress" --list l1 -d "Current sprint tasks"
cup filter run sprint-tasks
```

## Favorites

Favorites are local-only (not synced to ClickUp). Valid types: `sprint-folder`, `space`, `list`, `folder`, `view`, `task`. A favorited `sprint-folder` is used automatically by `cup sprint`.

| Command | What it does |
| --- | --- |
| `cup favorite add <type> <id> [alias] [-n name]` | Add a local favorite |
| `cup favorite remove <alias>` | Remove a favorite |
| `cup favorite list [--type t]` | List favorites (optionally filtered by type) |

```bash
cup favorite add sprint-folder 12345 --name "Team Sprint"
cup favorite add space 67890 eng
cup favorite list --type sprint-folder
cup favorite remove eng
```

## Output modes and TTY behavior

| Context | Default output | Override |
| --- | --- | --- |
| Terminal (TTY) | Interactive picker UI | `--json` for JSON |
| Piped / non-TTY | Markdown tables | `--json` for JSON |

- `cup task <id>` outputs a Markdown summary when piped; pass `--json` for the raw API object.
- Set `CU_OUTPUT=json` to force JSON whenever piped.
- In a TTY, task-listing commands (`tasks`, `search`, `sprint`, `overdue`, `assigned`, `inbox`, `summary`) open an interactive picker (`↑`/`↓` or `j`/`k` to move, `Space` to toggle, `Enter` to inspect, then option to open in browser).
- Other interactive prompts: sprint selection (multiple matches), workspace selection (`cup init`), agent selection (`cup skill`), and destructive confirmations (`delete`, `list-delete`, `folder-delete`, `space-delete`, `archive`, `view-delete`, `merge`, `webhook delete`).
- Strict argument parsing rejects excess or unknown arguments (exit code 1).
