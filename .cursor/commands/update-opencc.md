# /update-opencc — Refresh bundled OpenCC dictionaries

Bring `resources/opencc_python/` in line with upstream [BYVoid/OpenCC](https://github.com/BYVoid/OpenCC). This updates dictionaries and configs only. It does not bump the plugin version.

There is no `ver.1.4.3` branch or tag. The newest **release tag** is `ver.1.4.2`. Newer dictionary edits live on `master`. `NEWS.md` on `master` may contain an unpublished heading such as `Version 1.4.3` / `尚未發佈`; use that only as a display label (`ver.X.Y.Z-dev`), and say it is unreleased.

## Last sync

Read this block first. After every run, rewrite it so the next run can stop or sync without searching from scratch. Keep the commit that the files were copied from separate from the commit last compared, so a later `master` tip with no dictionary changes does not look like a new dictionary pin.

- Synced into the plugin: 2026-11-04
- Last checked: 2026-11-04
- Source: local `../OpenCC` (`master`, matches `origin/master`)
- Bundled commit: `fae2a0a9` (short `fae2a0a`)
- Bundled commit date: 2026-10-29 12:45:52 -0700
- Bundled subject: Add cross-compilation support for tools and data builds (#1501)
- Last checked commit: `fae2a0a9` (same as bundled)
- Label: `ver.1.4.3-dev` (unpublished `NEWS.md` heading on `master`; newest tag is `ver.1.4.2`)
- Check: the 17 upstream `.txt` names in `scripts/sync_opencc.py` match `../OpenCC/data/dictionary` at this commit

## Faster path

1. Read **Last sync** above. Do not clone if a checkout already exists.
2. Prefer the local checkout at `../gh/OpenCC`. Use another path only when the user passes one, or when `../gh/OpenCC` is missing. `/check-opencc` runs `git pull` there first; this command uses the checkout as it is unless the user asks to pull.
3. In that checkout run `git rev-parse HEAD` and `git log -1 --format='%h%n%ci%n%s'`.
4. If `HEAD` equals **Last checked commit**, stop. Say the dictionaries are already at that commit and quote the recorded subject and date. Do not copy files.
5. If `HEAD` differs, run `git log <last-checked>..HEAD -- data/dictionary data/config`.
   - No commits touch those paths: dictionaries are unchanged. Update **Last checked**, **Last checked commit**, and **Source** only.
   - Those paths changed: sync from this checkout (below), then rewrite the whole **Last sync** block, including **Bundled commit**.
6. Fetch or look up GitHub only when the local checkout is missing, or the user asks for a release tag that the checkout does not have.

## Which upstream revision

1. The pin inside the plugin is `resources/opencc_python/dictionary/readme.txt` (`commit <sha> (<tag>)`). **Last sync** should match it; if they disagree, trust the dictionary files and `readme.txt`, then fix this block.
2. `/update-opencc` with no argument: follow **Faster path**. Sync only when `data/dictionary` or `data/config` moved since **Last checked commit**. Label a release tag as `ver.X.Y.Z`. Label unreleased `master` as `ver.X.Y.Z-dev` from the unpublished `NEWS.md` heading. Do not invent a released version.
3. `/update-opencc ver.1.2.3`, a commit sha, or `master`: use that ref, from `../gh/OpenCC` when it contains the ref.
4. State the chosen ref, tag label, and whether it is a release or unreleased `master` before editing.

## Sync

Point the sync script at the checkout. Update the pin constants **before** running the script, because the script writes them into `readme.txt`:

1. `scripts/sync_opencc.py`
   - `OPENCC_COMMIT` = short sha
   - `OPENCC_TAG` = `ver.X.Y.Z` for a release, or `ver.X.Y.Z-dev` for unreleased `master`
2. Run:

```bash
python3 scripts/sync_opencc.py /path/to/opencc-checkout
```

The script copies the listed upstream `.txt` dictionaries, regenerates `TSCharactersExt.txt`, the `*Rev` dictionaries, and `STPhrases_GeneratedFromRegionalPhrases.txt`, rewrites config JSON from upstream `ocd2` entries to the `.txt` form this plugin loads, and refreshes the pin line in `dictionary/readme.txt`.

If an **existing** conversion config starts requiring a new dictionary or config file, add that file to `UPSTREAM_TXT_FILES` or `CONFIG_FILES` in `scripts/sync_opencc.py` and re-run. Leave experimental upstream modes (for example seal script) out unless the user asks for them or a bundled config now depends on those files.

## Keep the displayed version in step

These must match the pin written to `dictionary/readme.txt`:

1. `resources/user_dicts.py` → `_FALLBACK_COMMIT` and `_FALLBACK_TAG` (used when the readme pin cannot be read)
2. `i18n.py` → the About features lines that mention `OpenCC ver.…` dictionaries
3. **Last sync** in this file → bundled commit, commit date, subject, label, source, and today’s check date

Do not hand-edit upstream dictionary files after the script. The one exception is deleting rows from `ExtensionPhrases.txt` and `T2SExtensionPhrases.txt` in **After the sync**. Leave `KeepCharacters.txt` and `KeepCharacterExceptions.txt` in place. Do not change `opencc.py` unless upstream’s text-dictionary format itself changed and the current loader cannot read the new files.

## Verify

```bash
grep -n "OPENCC_COMMIT\|OPENCC_TAG" scripts/sync_opencc.py
grep -n "commit " resources/opencc_python/dictionary/readme.txt
grep -n "_FALLBACK_COMMIT\|_FALLBACK_TAG" resources/user_dicts.py
grep -n "OpenCC ver\." i18n.py
```

The commit and tag in those places must be the same string. **Last sync** in this file must name that same commit.

## After the sync

- Shrink `resources/opencc_python/dictionary/ExtensionPhrases.txt`. For each data row, convert the simplified key with the synced dictionaries only (no extension file): a `STPhrases.txt` hit uses the first target, otherwise each character uses the first `STCharacters.txt` target. Delete the row only when that result equals the row's target and `zhconv_loader.convert_text` for `zh-tw` and `zh-hk`, run on that target without the extension lock, leaves the target unchanged. That pass uses regional words only. If either pass rewrites it, keep the row. Keep the `#` header. Do not add rows. See `.cursor/rules/opencc-extension.mdc`.
- Shrink `resources/opencc_python/dictionary/T2SExtensionPhrases.txt`. For each data row, convert the traditional key with the synced dictionaries only (no `T2SExtensionPhrases.txt`) on `t2s` and on `tw2sp`, with Jieba on. Delete the row only when both results equal the row's target and `zhconv_loader.convert_text` for `zh-cn`, run on that target without the extension lock, leaves the target unchanged. If either conversion or the word pass still differs, keep the row. Keep the `#` header. Do not add rows.
- Rewrite **Last sync** before answering: synced date, last-checked date, source path, full and short commit, commit date, subject, label, and whether the 17 `.txt` files matched. Name any extension rows removed.
- Do **not** commit or push unless the user also ran `/push` or asked to commit.
- Do **not** package unless the user also ran `/pack` or `/build`.
- Do **not** bump the plugin version unless the user also ran `/upgrade-version`.
- Summarize the old pin, the new pin, whether it is a release or unreleased `master`, and the user-visible dictionary changes (phrase or character fixes). Skip build-system-only upstream commits.

## Never

- Report a released version that upstream has not tagged
- Leave `readme.txt`, `_FALLBACK_TAG`, the About `OpenCC ver.…` lines, and **Last sync** on different commits
- Commit the upstream OpenCC checkout into this repo
