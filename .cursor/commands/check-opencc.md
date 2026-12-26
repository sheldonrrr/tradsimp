# /check-opencc — See if upstream OpenCC moved, then sync and shrink the extension

Check the newest OpenCC revision. If dictionary or config data changed, sync it the same way as `/update-opencc`, then drop extension rows that upstream now covers.

This does not bump the plugin version, package a zip, or commit. Do those only when the user also ran `/upgrade-version`, `/pack`, `/build`, or `/push`.

Read `.cursor/rules/opencc-extension.mdc` before editing dictionaries.

## What is current

1. Read **Last sync** in `.cursor/commands/update-opencc.md`.
2. Read the pin in `resources/opencc_python/dictionary/readme.txt` (`commit <sha> (<tag>)`).
3. If those two commits disagree, trust the dictionary files and `readme.txt`, then fix **Last sync** after the sync below.

## Look up the newest OpenCC

The checkout is `../gh/OpenCC` (sibling of this repo, under `gh/`). Use another path only when the user passes one.

1. In that checkout run `git pull` first, so the local `master` matches upstream before any comparison. If the pull stops on local changes, stop and say so. Do not reset or force.
2. Record `HEAD` after the pull (`git rev-parse HEAD` and `git log -1 --format='%h%n%ci%n%s'`).
3. Record the newest `ver.*` tag (`git tag -l 'ver.*' --sort=-v:refname | head -1`). A tag and unreleased `master` are different. Label unreleased `master` as `ver.X.Y.Z-dev` from the unpublished `NEWS.md` heading. Do not invent a released version.
4. If `../gh/OpenCC` is missing, use GitHub `BYVoid/OpenCC` for `master`, the newest `ver.*` tag, and `NEWS.md`. Do not clone unless the user asks.

## Stop when nothing in the dictionaries moved

Compare the pulled `HEAD` with **Last checked commit**.

- Same commit: stop. Say the dictionaries are already at that commit. Quote the subject, date, and label. Count the data rows in `ExtensionPhrases.txt` and in `T2SExtensionPhrases.txt` (skip blank lines and `#` comments). Do not copy files.
- Different commit, but `git log <last-checked>..HEAD -- data/dictionary data/config` is empty: dictionaries are unchanged. Update **Last checked**, **Last checked commit**, and **Source** in `/update-opencc` only. Do not copy files. Still report the row counts in `ExtensionPhrases.txt` and `T2SExtensionPhrases.txt`.

## Sync when dictionaries or configs changed

Follow **Sync**, **Keep the displayed version in step**, and **Verify** in `.cursor/commands/update-opencc.md`. Point the script at `../gh/OpenCC` after the pull (or the ref the user named).

`scripts/sync_opencc.py` copies only `UPSTREAM_TXT_FILES`. `ExtensionPhrases.txt`, `T2SExtensionPhrases.txt`, `KeepCharacters.txt`, and `KeepCharacterExceptions.txt` stay where they are.

## Shrink the extension

After the copy, for each data row in `ExtensionPhrases.txt`:

1. Convert that simplified key with the dictionaries just synced, and without `ExtensionPhrases.txt`.
2. Phrase hit: use the first target in `STPhrases.txt` (text before the first space).
3. No phrase hit: convert each character with the first target in `STCharacters.txt`, and leave a character with no row unchanged.
4. Run the plugin's regional word pass (`zhconv_loader.convert_text`, no extension lock) for `zh-tw` and `zh-hk` on the row's target. That pass does not use the character tables.
5. Delete the row only when the OpenCC result equals the target and both passes leave that target unchanged. If either pass rewrites it, keep the row.
6. Keep the `#` header. Do not add rows in this step.

Then shrink `T2SExtensionPhrases.txt` the same way `/update-opencc` describes: convert each traditional key on `t2s` and `tw2sp` without that overlay, then run the `zh-cn` word pass without the lock. Drop a row only when both conversions and the word pass already leave the target unchanged.

Report which rows were removed and which remain. Then rewrite **Last sync** as `/update-opencc` requires, including today's check date.

## Never

- Overwrite `ExtensionPhrases.txt`, `T2SExtensionPhrases.txt`, `KeepCharacters.txt`, or `KeepCharacterExceptions.txt` with an upstream file
- Edit `STCharacters.txt` or `STPhrases.txt` by hand
- Report a released version that upstream has not tagged
- Commit, push, or package unless the user also asked
