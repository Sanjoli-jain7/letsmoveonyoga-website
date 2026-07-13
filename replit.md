# Let's MoveOn Yoga

Marketing website for Let's MoveOn Yoga (instructor Namrata Jain) in Jaipur — a 13-page static site presenting classes, schedule, gallery, testimonials, blog, workshops, location, and contact info.

## Run & Operate

- `pnpm --filter @workspace/api-server run dev` — run the API server (port 5000, currently unused by the yoga site)
- `pnpm --filter @workspace/lets-moveon-yoga run dev` — run the yoga site
- `pnpm run typecheck` — full typecheck across all packages
- `pnpm run build` — typecheck + build all packages
- `pnpm --filter @workspace/api-spec run codegen` — regenerate API hooks and Zod schemas from the OpenAPI spec
- `pnpm --filter @workspace/db run push` — push DB schema changes (dev only)
- Required env: `DATABASE_URL` — Postgres connection string

## Stack

- pnpm workspaces, Node.js 24, TypeScript 5.9
- API: Express 5 (scaffolded, not currently used by the yoga site)
- DB: PostgreSQL + Drizzle ORM (not currently used)
- `artifacts/lets-moveon-yoga`: plain static HTML/CSS/vanilla JS site served via Vite multi-page build — no React, no Tailwind, no framework, by explicit user request so pages stay hand-editable.

## Where things live

- `artifacts/lets-moveon-yoga/*.html` — the 13 site pages (index, about, classes, schedule, gallery, videos, testimonials, blog, blog-post, workshops, location, contact, faq), each hand-editable directly
- `artifacts/lets-moveon-yoga/style.css` — shared styles (earthy palette: sage green, warm beige, terracotta; Playfair Display + Montserrat)
- `artifacts/lets-moveon-yoga/script.js` — shared vanilla JS (mobile nav, scroll reveal, FAQ accordion)
- `artifacts/lets-moveon-yoga/vite.config.ts` — `build.rollupOptions.input` lists all 13 html entry points for the multi-page build; keep in sync if pages are renamed/added

## Architecture decisions

- The yoga site was deliberately built as plain static HTML/CSS/JS (not React) because the user wants to hand-edit files directly without a build step later — this is a workspace-wide default (react-vite) overridden for this one artifact.
- Contact form posts to Formspree; no backend/DB wired up (not requested).
- Location page uses a keyless Google Maps `output=embed` query URL (no API key needed) — do not switch to the Maps Embed API `pb=` format without a valid key, it returns "Invalid request".

## Product

13-page static marketing site: Home, About, Classes, Schedule, Gallery, Videos, Testimonials, Blog, Blog post template, Workshops, Location (with map), Contact (Formspree form), FAQ (accordion).

## User preferences

- User wants plain HTML/CSS/vanilla JS with no build tools/framework so they can hand-edit pages directly later — chose this explicitly over a React rebuild.

## Gotchas

- Real pricing, exact class schedule times, bios, testimonial authors, blog content, and workshop dates were not provided — those areas are marked with bracketed placeholders (e.g. `[ADD PRICING HERE]`) for the owner to fill in.
- Contact form needs a real Formspree endpoint ID pasted in before it will actually deliver messages.

## Pointers

- See the `pnpm-workspace` skill for workspace structure, TypeScript setup, and package details
