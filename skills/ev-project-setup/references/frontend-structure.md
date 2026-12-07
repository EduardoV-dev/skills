# Set Up a Feature-Based Frontend

Use this bundled guide for new Next.js App Router and React + Vite apps. For an existing project,
apply it only to the frontend layout changes approved in the migration plan. The examples show
where real code belongs, not a list of folders to generate. Do not fetch, clone, or inspect the
inspiration repository during setup. Official framework docs may still be used to check version-specific behavior.

All paths below are relative to the owning app: the repository root for standalone, or
`apps/<approved-app-name>/` for a monorepo. Keep manifests, framework config, environment files,
and `public/` (when needed) at that app root. Use `public/` for files served as-is; colocate
imported assets with their owner. Follow the installed EV coding rules for implementation details.

## Place Code by Ownership

| Who owns it? | Where it goes |
| --- | --- |
| The app shell, routing, layout, or wiring multiple features together | `src/app/` (the active App Router directory on an existing Next.js app) |
| A product capability, such as orders | `src/features/orders/`; name features for what users do, not for technical layers or URL segments |
| One route, component, or operation | Beside that owner: hooks, types, schemas, constants, styles, tests, and fixtures stay local |
| Multiple parts of one feature | A named module or a feature-local folder such as `components/`, `hooks/`, or `api/` when the feature grows |
| Multiple features and no dependency on a specific feature | The corresponding app-wide folder under `src/`, such as `components/ui/`, `hooks/`, `lib/`, or `types/` |
| Multiple apps in a monorepo | An existing or focused workspace package under `packages/`; declare the dependency and use its public exports |

- Keep small features flat where practical. Use kebab-case names and the EV `index.tsx` component
  entry convention. Preserve framework entry filenames and established styling. Avoid empty folders,
  speculative feature stubs, or a generic `shared/` directory alongside equivalent `src/` folders.
- Put feature-owned external requests and their query options or mutation hooks in the feature's
  `api/` when needed. Keep a genuinely shared transport client in `src/lib/`; that client must not
  know product endpoints or import their features. Use the existing EV environment constants
  boundary for public configuration. Keep form and UI state local and remote data with the owning
  data-fetching layer. Create feature or app-wide stores only for state actually shared at that scope.
- Colocate unit and feature integration tests. Put route-composition tests with the route, reusable
  test helpers in `src/testing/`, and cross-route browser flows in app-level `e2e/` if configured.
  Production modules must not import test helpers or mocks.

## Keep Imports One-Way

| Importer | May import app modules from |
| --- | --- |
| App entry, shell, or route | Its own app layer, named modules from features, and shared code |
| A feature | Its own feature and shared code; never `app` or a sibling feature |
| Shared code | Other shared modules; never `app` or a feature |

- Compose two features in an app page, layout, or route adapter. Pass data, callbacks, or rendered
  slots instead of having one feature import the other. If both need the same contract, extract the
  smallest feature-independent module; if the code belongs to one cohesive capability, keep it in
  one feature instead of introducing a circular split.
- In new apps, map `@/*` to that app's `src/*` in the effective TypeScript and runtime configuration,
  and in the test resolver if it needs separate setup. Use the alias when it shortens the module
  specifier; keep shorter or equally short relative imports. Never alias another app's source.
- Import the module that implements the behavior, e.g. `@/features/orders/components/order-list`.
  Its `index.tsx` is the component implementation, not a feature-wide barrel. Do not generate broad
  re-export files; workspace packages may still define intentional public entry points.
- Apply the boundaries to resolved imports (including relative, alias, type-only, lazy imports, and
  re-exports). Reuse compatible, approved import-boundary lint rules where available. Otherwise
  inspect changed imports; do not add a linter or plugin just to copy upstream enforcement.

## Next.js App Router

```text
<app-root>/
├── next.config.*
└── src/
    ├── app/
    │   ├── layout.tsx
    │   └── page.tsx                       # /, composes the starter UI
    └── features/
        └── welcome/
            └── components/welcome-screen/index.tsx
```

- Scaffold new apps with `src/app/` as the App Router root. Do not leave a competing app-root
  `app/` when moving to `src/app/`; the root router takes precedence. Preserve an existing root
  `app/` unless moving it was approved. This guide does not convert a Pages Router app.
- Keep `page.tsx`, `layout.tsx`, loading/error files, metadata, and `route.ts` handlers in their
  framework-required locations. Keep them thin: route parameters, metadata, server data loading,
  redirects, and feature composition belong here; substantial feature UI and workflows do not.
  In an integrated app, keep HTTP entry points in the router and the invoked server implementation
  with its owner, not in a browser-facing API module.
- Use `(group)` for a real layout or organization need without adding a URL segment. Use private
  folders such as `_components/` for implementation details specific to a route, not as a second
  `features/` tree. For example, `app/(shop)/orders/page.tsx` serves `/orders` and can compose
  `features/orders/` with `features/shipping/`; neither feature imports the other.
- Keep pages and layouts as Server Components by default. When needed, wrap consumers at the
  narrowest layout with a client provider that accepts children. Mark interactive entry modules
  with `"use client"`; trace their imports so server-only data, database access, and secrets stay
  outside that graph. Keep feature-owned server implementations in distinct modules (e.g.
  `features/orders/server/`) and avoid mixing server and browser exports in a barrel.

## React + Vite

```text
<app-root>/
├── index.html                             # loads /src/main.tsx
├── vite.config.*                          # or the selected Vite+ config
└── src/
    ├── main.tsx                           # mounts React
    ├── app/
    │   └── index.tsx                      # root component and app composition
    └── features/
        └── welcome/
            └── components/welcome-screen/index.tsx
```

- Keep Vite's HTML entry at its configured root (the app root by default). Keep `main.tsx` limited
  to mounting the app and bootstrap concerns. Put app-wide providers under `src/app/` only when needed;
  keep feature-only providers in their feature and mount them at the closest consumer boundary.
- With an approved router, add `src/app/router.tsx` and `src/app/routes/` for route registration
  and route adapters. Routes own URL params, navigation orchestration, and feature composition.
  Without a router, render the initial screen from the app component and omit router files and
  dependencies. Vite does not turn these folders into routes on its own.
- Match the TypeScript alias with the effective Vite resolver (for `resolve.alias`, use an absolute
  filesystem path) and the test runner. Keep server entry points and private environment variables
  out of the SPA. `VITE_*` variables are public to the browser.

## Apply and Verify

1. In stage 4, show the app-relative entry points, folders with actual files, any alias changes,
   and the router choice. For migration, list approved moves by source and destination and call out
   affected URLs, entry points, and checks. Preserve routes, behavior, and working tooling by default.
2. In stage 5, use the applicable tree as a map for the approved starter or moves. Record the
   resolved app layout, feature/shared ownership, import direction, alias, and approved exceptions
   in `docs/project/README.md` so later work can follow these choices without a source checkout.
3. Verify the app entry and affected routes in the running app, and run the existing typecheck,
   tests, and production build to exercise moved imports and aliases. Check import directions and
   make sure optional directories have real consumers. Compare migrated routes and checks with the
   baseline; an already-current layout must leave no diff.

## Design source

Adapted from [Bulletproof React's project structure guide](https://github.com/alan2207/bulletproof-react/blob/9506629ed003a561c6627735480cce4994244bb4/docs/project-structure.md)
and its App Router and Vite examples. This citation is for maintainers; the local rules above are
the setup contract. Do not copy upstream sample features, dependencies, or configuration into target projects.
