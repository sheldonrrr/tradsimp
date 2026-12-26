# /upgrade-version — Bump plugin version

Follow the project rule in `.cursor/rules/version-update.mdc` end-to-end.

## Target version

`X.Y.Z` splits in two. `X.Y` is the version users see. `Z` is the test build. It only increases, and a version bump never resets it.

- A full `X.Y.Z` (for example `/upgrade-version 3.5.5`) is used as written.
- Two numbers, such as `/upgrade-version 1.3` while the current version is `1.2.3`, change only the visible version. Keep the latest build, so the result is `1.3.3`.
- The same when the user says “upgrade the version to 1.3” without a third number. `1.3` means change the first and second numbers. Do not write `1.3.0`.
- If they name no number, infer the next visible version from `PLUGIN_VERSION` in `__init__.py` and still keep the current build: features raise the second number, breaking changes raise the first.
- State the chosen `X.Y.Z` before editing.
- Do not run `scripts/bump-build.sh`. `caldbg-tsc-ag` already adds 1 to the build. Packaging is `/build` and does not add 1.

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
5. **About recent update** → `About whats new` in `i18n.py`, `i18n_ja.py`, and `i18n_vi.py`
   - Keep one or two plain sentences
   - A lexicon change can say the conversion lexicon was upgraded
   - Do not list detailed form replacements, Nowtiny promotion, or added suggested-app cards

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
