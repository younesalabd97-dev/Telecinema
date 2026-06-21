# TeleCinema

A YouTube watch party web app + Telegram bot. Users create rooms, invite friends with a code, and watch YouTube videos in real-time sync. The room owner controls play/pause/seek; everyone else watches together. Live chat is built in.

## Run & Operate

- `pnpm --filter @workspace/api-server run dev` — run the API server (port 8080, WebSocket at `/ws`)
- `pnpm --filter @workspace/telecinema run dev` — run the React web frontend
- `python bot/main.py` — run the Telegram bot
- `pnpm run typecheck` — full typecheck across all packages
- `pnpm run build` — typecheck + build all packages
- `pnpm --filter @workspace/api-spec run codegen` — regenerate API hooks and Zod schemas from the OpenAPI spec
- Required env: `TELEGRAM_BOT_TOKEN` — Telegram bot token from @BotFather

## Stack

- pnpm workspaces, Node.js 24, TypeScript 5.9, Python 3.11
- Frontend: React + Vite + Tailwind v4 (dark cinematic theme)
- API: Express 5 + WebSocket (`ws` library) at `/ws`
- Real-time: native WebSocket — rooms, playback sync, live chat
- Validation: Zod (`zod/v4`), `drizzle-zod`
- API codegen: Orval (from OpenAPI spec)
- Build: esbuild (CJS bundle)
- Telegram: `python-telegram-bot` (bot) + Telegram Login Widget (web)

## Where things live

- `artifacts/api-server/src/` — Express API + WebSocket server
- `artifacts/api-server/src/lib/rooms.ts` — in-memory room state
- `artifacts/api-server/src/lib/ws-server.ts` — WebSocket server + sync logic
- `artifacts/api-server/src/lib/telegram.ts` — Telegram auth verification
- `artifacts/api-server/src/routes/` — REST routes (config, auth, rooms)
- `artifacts/telecinema/src/` — React frontend
- `bot/` — Python Telegram bot
- `lib/api-spec/openapi.yaml` — API contract (source of truth)

## Architecture decisions

- WebSocket path `/ws` is exposed via the API server artifact.toml so the proxy forwards WS upgrades correctly.
- Room state is stored in-memory (Map) — rooms persist only while the server is running. A DB layer can be added for persistence.
- Telegram Login Widget requires the domain to be registered with @BotFather via `/setdomain`. Works in production only.
- YouTube IFrame API is loaded dynamically; `isSyncing` ref flag prevents echo loops when applying server-sent playback commands.
- `dark` class is applied to `<html>` at root level in `main.tsx` for the cinematic dark theme.

## Product

- **Home**: Telegram login, create a room (paste YouTube URL), join with room code, browse active rooms.
- **Watch Room**: Full-width YouTube player, owner controls (play/pause/seek/change video), live chat panel, viewer count, room code for sharing. New joiners auto-sync to current position.
- **Telegram Bot**: `/create_room`, `/join_room`, `/play`, `/pause`, `/seek`, `/chat`, `/kick`, `/close_room`.

## User preferences

_Populate as you build — explicit user instructions worth remembering across sessions._

## Gotchas

- Telegram Login Widget shows "Bot domain invalid" in dev — register domain with @BotFather: `/setdomain` → enter your `.replit.app` URL.
- Always re-run codegen after changing `lib/api-spec/openapi.yaml`.
- Never use `console.log` in server code — use `req.log` (in handlers) or `logger` singleton.

## Pointers

- See the `pnpm-workspace` skill for workspace structure, TypeScript setup, and package details
