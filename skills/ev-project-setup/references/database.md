# Scaffold Prisma and Local PostgreSQL

## Choose one Prisma owner in stage 2

When a monorepo has a frontend and a separate backend and uses Prisma, offer both options in the
same application-stack prompt. Substitute the chosen backend name for `<backend-name>`.

| Owner | Schema and migrations | When to choose it |
| --- | --- | --- |
| `apps/<backend-name>` | `apps/<backend-name>/prisma/` | Simpler when only the backend uses the database. |
| `packages/database` | `packages/database/prisma/` | A dedicated workspace for separate server-side consumers. |

Recommend backend ownership for one consumer and confirm the choice in stage 4. For a backend-only
or standalone project, default to the backend's own directory. Preserve existing Prisma ownership
and migration history unless the user approves a move.

## Scaffold the chosen owner

Keep the schema, migrations, Prisma config, client generation, and CLI scripts together. Create
`.env.example` in the owning workspace with every variable its scripts actually read, including
`DATABASE_URL`. Use local placeholders, ignore real `.env` files, and keep database credentials out
of client bundles. With Prisma 7, load the owner's `.env` in `prisma.config.ts` and resolve schema
and migration paths relative to that config. Keep client generation and build runnable without
database credentials or a live database; database operations must use an explicit connection.

For `packages/database`, scaffold this layout:

```text
packages/database/
├── prisma/
│   ├── schema.prisma
│   └── migrations/
├── src/
│   ├── generated/    # Created by client generation; ignored by Git
│   ├── seed/
│   ├── utils/
│   └── client.ts
├── .env.example
├── package.json
├── prisma.config.ts
├── tsconfig.build.json
└── tsconfig.json
```

- Track `src/seed/`, `src/utils/`, and `prisma/migrations/` with a `.gitkeep` where empty. Add seed
  scripts only for real seed entry points; don't add example domain data or unrelated utilities.
- Use a private `@repo/database` workspace with a server-only `./client` export. For an ESM build,
  point `types` and `default` at `./dist/client.d.ts` and `./dist/client.js`; expose the client
  through `src/client.ts`. Keep Prisma and its PostgreSQL adapter dependencies with the owner,
  using compatible versions. Add `vite.config.ts` and `lint-staged.config.mjs` when selected.
- Provide `db:generate`, `db:validate`, `db:migrate`, `db:migrate:create`, `db:deploy`, and
  `db:status` from the owning workspace. For Prisma 7, these map to `generate`, `validate`,
  `migrate dev`, `migrate dev --create-only`, `migrate deploy`, and `migrate status`, with
  `--config prisma.config.ts`. Make build run client generation before TypeScript compilation.
  Generate the client before typechecks or tests that use it. If consumers import `dist/` exports,
  run the database package build before those checks on a clean checkout.
- Declare `@repo/database` as a workspace dependency only of server-side consumers. Ensure their
  builds follow the package build and their CI watches package changes. Ignore generated client
  files and build output; track the schema and migration history.

## Put Compose with the backend

For a backend using PostgreSQL, copy or adapt the [Compose example](../assets/postgres/compose.yml)
to `apps/<backend-name>/compose.yml`. If the standalone backend lives at the root, put `compose.yml`
there. Keep Compose with the backend even when Prisma lives in `packages/database`. Preserve working
Compose services when migrating. Use the example's named volume and loopback port for local development.

Create or extend the backend's `.env.example` with local placeholders for `POSTGRES_DB`,
`POSTGRES_USER`, `POSTGRES_PASSWORD`, and `POSTGRES_PORT`. Document copying it to a local `.env`, choosing
a local password, and setting a matching `DATABASE_URL` in the backend and in the Prisma owner's
`.env` if those are separate. Use the published port in the host connection URL; URL-encode
credentials as needed. Keep local Compose settings separate from hosted credentials.

From the backend directory, document `docker compose up -d --wait db` and `docker compose down`.
Validate the config with `docker compose --env-file .env.example config --quiet`, and verify Prisma
generation and typechecking on a clean checkout. Exercise migrations only against disposable local
PostgreSQL; never reset or migrate a shared or production database during setup.
