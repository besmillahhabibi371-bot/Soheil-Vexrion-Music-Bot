# Vexrion Music Bot — Project Memory

Last updated: 2026-11-29

This file is the durable handoff note for continuing the project in a future chat. Read it before making changes.

## Project identity
- Project/bot working name: Vexrion Music Bot.
- GitHub repository: `besmillahhabibi371-bot/Soheil-Vexrion-Music-Bot`.
- Default branch: `main`.
- Repository is public. Never put secrets in it.
- Repository description: `A powerful, stable, and free Discord music bot built with Python by Soheil.`

## User requirements and hard constraints
- Budget is zero. Do not activate, recommend as the chosen solution, or incur paid services without explicit permission.
- The bot should connect to a Discord server Voice Channel and play music.
- Priorities: stability, responsiveness, clear error handling, and avoiding hangs or unexpected disconnects.
- Work step by step. The assistant should do repository/code/documentation work when authorized and ask the user only for unavoidable account-side actions.
- Use only audio sources the user is authorized to stream. Do not bypass platform restrictions or rely on fragile scraping.
- Keep Discord tokens and API keys out of source code and GitHub. Use environment variables or host secrets.
- GitHub is source control, not an always-on host. 24/7 voice operation needs a suitable persistent host; do not claim GitHub alone runs the bot.
- A previous FadeHost Starter option showed a charge (about $1.67/month billed annually at $20) and was rejected because the budget is zero.

## Related but separate projects
- `VexrionSelfBot-AI` is a separate earlier repository/project; do not mix it into this Discord music bot without explicit instruction.
- `TelegramVoiceBot` / `@SoheilVexrion_bot` is a separate Telegram voice-to-text project; do not mix its token, code, or deployment into this Discord project.

## Current repository contents
- `main.py`: initial Discord bot entry point with join, play (direct HTTP(S) audio URL only), pause, resume, skip, queue, stop, leave, and help commands.
- `requirements.txt`: Python dependencies (`discord.py[voice]`, `python-dotenv`).
- `.env.example`: safe environment-variable template. Real `.env` and token are not committed.
- `README.md`: setup notes, commands, playback restrictions, and hosting caveat.
- These files were committed to `main` on 2026-11-29 and fetched back successfully to verify they exist. The bot has NOT yet been run or end-to-end tested.

## Important implementation caveat
The current `main.py` is only a starter implementation, not a validated production bot. Before deployment, review and test queue transitions, playback completion/error handling, FFmpeg availability, Discord intents/permissions, voice connectivity, and dependency compatibility. In particular, test that skip/stop do not accidentally start another queued track. Do not claim the bot is stable or operational until tests pass.

## GitHub connection status
- The GitHub repository lookup reported push permission for the connected account.
- Creating/updating files succeeded on 2026-11-29; the four current files were fetched back successfully.
- The user configured the GitHub App installation's repository access to `Only select repositories` and saved it, selecting this project repository.

## Composio / hosting
- The user mentioned wanting to use a service pronounced like “Composio/Compos” after the initial files were created. The exact intended Composio workflow and permissions were not yet clarified or configured in this project.
- No hosting provider has been selected or deployed.
- Do not assume Composio is a host. Clarify its intended role before using it; it may coordinate app integrations rather than run a persistent Discord voice process.

## Next steps (resume here)
1. Review and improve `main.py` before testing; fix queue/after-callback edge cases and add robust validation/error reporting.
2. Confirm Discord application/bot setup and required intents/permissions. Ask the user to enter the token only into a secure environment/host secret field; never ask them to paste it into chat.
3. Test locally with FFmpeg and an authorized direct audio URL, including join/play/queue/pause/resume/skip/stop/reconnect.
4. Only after local tests, investigate genuinely free persistent hosting that supports Discord voice networking. Verify current free-tier limits and do not create paid resources.
5. Clarify what the user intended to do with Composio and whether it is connected/authorized for a specific action.

## Archive source files
- Earlier project archive in the user's Library: `discord_music_bot_archive_v2.pdf`.
- Earlier editable archive in the user's Library: `discord_music_bot_archive_v2.docx`.
- Those archives contain the original goals, constraints, separation from Telegram/selfbot projects, and recovery instructions. They predate the current repository implementation; this file supersedes their old status section.

## Recovery instruction for a future assistant
Read this file and the two archive files before continuing. Preserve the zero-cost constraint and project separation. Check the live GitHub repository before editing. Report verified facts separately from assumptions. Continue from the next step above; do not restart the project or claim testing/deployment that has not happened.
