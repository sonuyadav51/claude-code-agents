# Project name (Next.js)

One or two sentences: what this site or app does.

## Commands
- Install: `npm ci`
- Dev: `npm run dev`
- Type check: `npx tsc --noEmit`
- Lint: `npm run lint`
- Tests: `npm test`
- Build (must pass before pushing): `npm run build`

## Conventions
- App Router. Server Components by default; add `"use client"` only for state, effects or browser APIs.
- Data fetching in Server Components or route handlers, not in client effects.
- Environment variables used in the browser must start with `NEXT_PUBLIC_`; never put secrets in them.
- Images through `next/image` with width and height to avoid layout shift.

## Rules
- Keep components small and colocated with the route that uses them; shared ones go in `components/`.
- Every page has a title and description (metadata export).
- Accessibility: real buttons and links, labels on inputs, visible focus, no text in images.

## Before you finish
- `npx tsc --noEmit`, `npm run lint` and `npm run build` pass.
- Check the page in the browser at phone and desktop widths.
