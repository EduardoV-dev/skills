# Select and Configure Starter Dependencies

## Package choices

In stage 3, present these choices only for the selected stacks. Preselect the recommended packages,
let the user decline them individually or accept all, and leave opt-in packages unselected. Treat
the three frontend form packages as one choice. Reuse earlier answers. List required integrations
in the stage 4 plan without offering them as toggles. For migrations and repairs, keep existing
dependencies and configuration unless the user approves a change.

| New app | Preselected | Opt-in | Required |
| --- | --- | --- | --- |
| React + Vite or Next.js frontend | `@tanstack/react-query`, `axios`, `better-auth`, `react-hook-form` + `@hookform/resolvers` + `zod`, `react-loading-skeleton` | `throttle-debounce`, `zustand`; `react-router` for Vite only | React Compiler |
| Express, Hono, or integrated Next.js API | `better-auth`, `pino`, `zod` | — | Scalar from OpenAPI |
| NestJS API | `better-auth`, `pino` | — | Scalar from OpenAPI, `class-validator` + `class-transformer` for DTOs |

Apply the API row to integrated Next.js only if the app is also being scaffolded as a backend. Use
Next.js routing; never offer or add `react-router` there. If `throttle-debounce` is chosen and the
selected release has no bundled types, add `@types/throttle-debounce` as a dev dependency.

## Configure the starter

- Declare approved packages in the app that uses them, including app-specific compiler plugins as dev
  dependencies. A standalone app owns them at its root. For an integrated app, install a package once
  if either role selected it; don't activate it for the role that declined it. Verify compatible
  versions and list any required companion packages before approval.
- **React Compiler:** Enable it in the app's effective development and build config, regardless of
  optional selections. For Next.js, use `create-next-app --react-compiler` where supported, or enable
  `reactCompiler: true` in `next.config.*` on supported releases. Ensure `babel-plugin-react-compiler`
  is declared. For Vite with `@vitejs/plugin-react` v6+, use `reactCompilerPreset()` with
  `@rolldown/plugin-babel`, `@babel/core`, and `babel-plugin-react-compiler`; check peer and type
  dependencies for the chosen versions. Use the documented inline Babel plugin for older versions
  that support it. Preserve the compiler setup when merging Vite+ config. Use the compiler's default
  automatic mode, not annotation-only mode.
- **Scalar:** Serve `/docs` using the framework adapter: `@scalar/express-api-reference`,
  `@scalar/hono-api-reference`, `@scalar/nextjs-api-reference`, or `@scalar/nestjs-api-reference`.
  Feed it an OpenAPI document that describes the real starter endpoint. Use `@nestjs/swagger` to
  generate the NestJS document, following `ev-nestjs-rules` for the `/api` prefix and `/docs` outside
  it. Where no generator is configured, check in a minimal OpenAPI document alongside the starter.
  If Zod is declined, use an OpenAPI source that doesn't require adding Zod.
- **Validation and logging:** Use selected Zod schemas at non-Nest API input boundaries. In NestJS,
  use DTO classes with `class-validator` and `class-transformer` and register the global
  `ValidationPipe` per `ev-nestjs-rules`; do not add Zod for NestJS request DTOs. If Pino is selected,
  use it for structured server logging; keep secrets, tokens, and credentials out of logs.
- **Better Auth:** Install it for each approved role. A React client uses `better-auth/react` and
  connects to the chosen auth server when one is available. Do not enable auth endpoints, provision
  a database, or require auth secrets just to run the starter. Report any auth setup still needed.

## Verification

- Compare app manifests with the approved and declined choices. Verify a frozen install and build.
- For React + Vite and Next.js, verify a starter component is actually compiled: inspect its output
  for compiler-generated memoization or check for its Memo badge in React DevTools. A dependency or
  config entry alone does not prove the compiler ran.
- On each backend, verify `/docs` renders and the OpenAPI contract documents the actual starter
  route and response. For NestJS, check that the global pipe accepts valid DTO input and rejects
  invalid or unknown fields; use a focused test if no starter route accepts a DTO.
