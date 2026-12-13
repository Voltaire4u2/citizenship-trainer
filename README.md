# Citizenship Trainer — Phase 1 (0.1.0)
Mobile-first React/TypeScript PWA foundation for the 2025 civics test. No voice, hints, runtime AI or server. Phase 0 source data and documentation are retained unchanged (see PHASE0.md).

## Run locally
Install Node.js 22, then `npm install`, `npm test`, `npm run dev`. For production verification run `npm run build` and `npm run preview`. The service worker is enabled in production builds, not the default development server. Commit the generated package-lock.json after the first successful install; switch CI to npm ci for reproducible builds.

## GitHub Pages
Create a repository, copy the contents of this directory into its root, commit and push to main. In Settings > Pages select GitHub Actions as the source. Run the Deploy citizenship trainer workflow. The workflow builds and tests before publishing. Relative base paths and hash routing support project Pages URLs. Open the deployed HTTPS URL in Android Chrome, wait for offline cache readiness, then use Install app/Add to Home screen. Verify airplane-mode reload and settings persistence.

## Scope
Implemented source: dashboard, searchable question browser, region/district preferences, local IndexedDB schema, preference persistence, theme, PWA manifest/icons/cache and update prompt, data loading and basic validation, route placeholders. No actual study sessions, grading, scheduler, exam history, backup/import, manual officeholder editor or mastery calculation yet. Dashboard reads stored progress; a fresh install correctly shows zero mastered. Dynamic answers remain incomplete and may be stale; the browser shows unresolved answers and verification dates. Settings for future engines are stored but not yet used by those engines.

## Verification status
Phase 0 Python validation can be rerun with `python scripts/validate_questions.py` (Poppler and jsonschema required). Phase 1 dependency installation was blocked by DNS/network access to npm; TypeScript full type checking, Vite build, Vitest, browser, offline and Android install checks remain pending. Do not treat this as a deployed or tested PWA. No package lock is supplied because installation could not run. No GitHub repository was created or modified.
