# Practical AI at Work — Prompts Library website

Every push to main builds the site from tracked Markdown resources in prompts/, skills/ (one SKILL.md per skill), workflows/, resources/ and planned/. Supporting files and collection READMEs are not separate cards. Existing catalog.json metadata is reused; new files are discovered without a separate website index. Planned ideas are marked and lack copy actions. Platform and topic labels are inferred from titles and descriptions, not verified compatibility. Portable text prompts are tagged with the platforms described in the repository README. Skill-compatible AI is not a guarantee of installation support. Dates refer to Git history at the current path.

## Local preview
Run python3 scripts/build_pages.py and python3 -m http.server 8000 --directory _site. Open http://localhost:8000.

## Publishing
If automatic enabling fails, in Settings → Pages choose GitHub Actions as the source, then run Build and publish Prompts Library from Actions. No paid hosting, API key, database or external service is needed.

## Tests
Run python3 site/test-build.py and node --test site/test-search.mjs. For browser tests: npm install --no-save --no-package-lock playwright@1.56.1; npx playwright install chromium; python3 scripts/build_pages.py; node site/test-browser.mjs. The workflow runs these tests before deployment. Improve resource titles, descriptions or catalog functions to refine inferred tags.
