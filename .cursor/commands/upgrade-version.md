# /upgrade-version — Bump plugin version

Follow the project rule in `.cursor/rules/version-update.mdc` end-to-end.

## Target version

- If the user wrote a version after the command (e.g. `/upgrade-version 3.5.5`), use that `X.Y.Z`.
- Otherwise infer the next version from `PLUGIN_VERSION` in `__init__.py`:
  - features → MINOR + 1, keep BUILD
  - breaking → MAJOR + 1, keep BUILD
  - The third number is the local test count. Do not add 1 to it here, and do not reset it to 0.
- State the chosen version before editing; if ambiguous, ask once.
- Do not run `scripts/bump-build.sh`. `caldbg-tsc-ag` already adds 1. Packaging is `/build` and does not add 1.

## Required updates (keep it simple)

1. `__init__.py`
   - `PLUGIN_VERSION_TUPLE = (X, Y, Z)`
   - `PLUGIN_VERSION = 'X.Y.Z'`
   - `PLUGIN_RELEASED` / `PLUGIN_ABOUT_LAST_UPDATED` → today’s date (match existing formats)
2. README version lines (keep in sync):
   - `README.md` → `Current version: X.Y.Z`
   - `README.zh-CN.md` → `当前版本：X.Y.Z`
   - `README.zh-TW.md` → `目前版本：X.Y.Z`
3. `i18n.py` → `Plugin catalog released` date strings if the release date changed
4. **MobileRead post** → `release/mobileread-post-X.Y.Z.md`
   - Replace the previous `release/mobileread-post-*.md` (keep only the current version file)
   - Same BBCode skeleton as before (title, thread links, install, zip name)
   - Highlights: **short, plain language, user-facing** — not a technical changelog
   - Lead with the user’s stated focus when given

Verify with:

```bash
grep -n "PLUGIN_VERSION\|PLUGIN_VERSION_TUPLE\|PLUGIN_RELEASED\|Current version\|当前版本\|目前版本" __init__.py README.md README.zh-CN.md README.zh-TW.md
ls release/mobileread-post-*.md
```

## After version bump

- Do **not** commit/push unless the user also ran `/push` or asked to commit.
- Do **not** package unless the user also ran `/pack` or asked to package.
- Summarize what changed and the new version.

## Never

- Update only the string and forget `PLUGIN_VERSION_TUPLE` (Calibre reads the tuple)
- Leave README “current version” lines on an old number
- Skip or over-engineer the MobileRead post
