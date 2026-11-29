---
name: vite
description: Vite build and development server conventions. Use when editing Vite configuration, environment variables or bundle settings.
---

# vite

Builds on: typescript

- Keep configuration minimal and typed (`vite.config.ts`).
- Only `VITE_`-prefixed variables reach the browser, so never put a secret in one.
- Split code by route; keep the bundle-size limit in CI and explain any increase.
