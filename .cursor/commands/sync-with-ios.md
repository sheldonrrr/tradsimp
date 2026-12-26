# /sync-with-ios — Send Simplified and Traditional form changes to the iOS app

The iOS app at `../simptrad` follows this plugin’s Simplified and Traditional character forms, word forms, and the conversion logic that applies them. Its own pull command is `../simptrad/.cursor/commands/sync.md`. `/sync-with-ios` is the same job started from this repo: if this plugin has newer form changes, port them into that app.

This does not bump either version, rewrite the iOS Welcome recent-update text, package a zip, commit, or push. Do those only when the user also asks.

## Last sync

Read this block first. After every run, rewrite it, and rewrite **Last sync** in `../simptrad/.cursor/commands/sync.md`, so the next run on either side can compare without searching from scratch.

- Checked: 2026-12-25
- Plugin remote: `origin/main`
- Pushed plugin commit: `fcc3c0e` (`fcc3c0ed9dbcdee738f6833ee881b3920d4b9704`), version `5.4.53`
- Synced conversion source: local plugin working tree, newer than the push
- Synced plugin version string in that working tree: `5.5.65` (not on `origin/main` yet)
- Overlay rows: `KeepCharacters.txt` keeps 范, 岳, 征, 干, and 岩; plugin `KeepCharacterExceptions.txt` has 1536 word rows and iOS keeps 3 later local rows; plugin `ExtensionPhrases.txt` has 42 word rows and iOS keeps 11 later local rows; `T2SExtensionPhrases.txt` has 173 word rows and was copied into the iOS app
- Conversion logic ported: traditional-to-simplified overlay ahead of OpenCC in every t2s-family group, Jieba keys, and the zh-cn identity lock
- `DictionaryLibrary.rulesUpdated` in the iOS app is `2026-12-25`
- Guidance ported: iOS `/recent-changes` checks `rulesUpdated` and keeps Welcome recent-update text short
- Left in the plugin: Calibre dictionary-manager strings, language-sense confirmation, packaging, MobileRead notes, and the plugin About recent-update line

## What to inspect

Read `../simptrad/.cursor/commands/sync.md` before editing the iOS app. Follow its porting rules.

In this repo:

1. Read `PLUGIN_VERSION` in `__init__.py`, and `git status -sb` plus `git diff --stat`.
2. Compare the working tree with **Last sync**. Uncommitted form changes count. The user asked to sync recent changes, so include the working tree, and say which version string is only local.
3. If the form data and conversion logic have not moved since **Last sync**, and the iOS copies already match, stop. Say the iOS app already follows this plugin.

When something moved, inspect the conversion paths the iOS app already runs:

- OpenCC dictionaries and configs under `resources/opencc_python/`
- Developer overlays: `ExtensionPhrases.txt`, `T2SExtensionPhrases.txt`, `KeepCharacters.txt`, `KeepCharacterExceptions.txt`
- `resources/opencc_python/opencc.py` conversion, segmentation, keep-character, and extension behavior
- Jieba phrase files that keep those words together
- Wikipedia / zhconv regional-word rules
- Book conversion behavior the iOS app already has: chapter links, footnotes, image removal, punctuation, bilingual text, text direction, language labels

Leave Calibre-only work in this plugin: dialog layout, dictionary-manager windows, Fanhuaji, packaging, MobileRead posts, and a UI language the iOS app does not ship.

## Port into the iOS app

Copy overlay dictionaries into `../simptrad/Sources/SimpTradIOS/Resources/OpenCC/dictionary/`. Keep that app’s header comments. Copy the data rows. Port logic into the matching Swift files under `../simptrad/Sources/SimpTradCore/`. Add or adjust tests in `../simptrad/Tests/SimpTradCoreTests/`. Do not run `xcodebuild` or Simulator.

If a user-visible string in the iOS app must change, fill `en`, `zh-Hans`, `zh-Hant`, `zh-HK`, and `vi`. Do not replace Welcome recent-update text unless the user chooses the wording. Do not bump the iOS `MARKETING_VERSION` or build number unless the user asks.

## After the sync

Rewrite **Last sync** here and in `../simptrad/.cursor/commands/sync.md`: check date, plugin version, whether the synced files came from a push or from a newer working tree, and the form-data result.

Tell the user the plugin version, what was related, what was ported, and what stayed in the plugin. If nothing related changed, say that and leave the iOS app alone.
