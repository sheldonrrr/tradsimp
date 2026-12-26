# /recent-changes — Report recent plugin work and check the lexicon date

Summarize what changed recently in this plugin, including the working tree. Then check whether the lexicon date beside the OpenCC version still matches those conversion changes.

This does not bump the plugin version, package a zip, commit, push, or sync the iOS app unless the user also asks.

## Last report

Read this block first. After every run, rewrite it so the next run can compare without searching from scratch.

- Checked: 2026-12-25
- Plugin remote: `origin/main`
- Pushed plugin commit: `fcc3c0e` (`fcc3c0ed9dbcdee738f6833ee881b3920d4b9704`), version `5.4.53`
- Working-tree plugin version: `5.5.65` (not on `origin/main` yet)
- `LEXICON_UPDATED`: `2026-12-25`
- Conversion window label: OpenCC `1.4.3` · Rules updated 25 Dec 2026
- Recent conversion work in the working tree: traditional-to-simplified overlay rows, including `症候群` staying `症候群`, `綜合症` / `綜合徵` becoming `综合症`, and `黃巖島` / `民主礁` becoming `黄岩岛`

## What to inspect

1. Read `PLUGIN_VERSION` in `__init__.py` and `LEXICON_UPDATED` in `resources/user_dicts.py`.
2. Run `git status -sb`, `git diff --stat`, and `git log -8 --oneline`. Also read `git log -1 --format='%h %ad %s' --date=short origin/main`.
3. Compare the working tree and any commits after **Last report**. Uncommitted work counts.
4. Separate conversion changes from other work:
   - Conversion: OpenCC dictionaries and configs, `ExtensionPhrases.txt`, `T2SExtensionPhrases.txt`, `KeepCharacters.txt`, `KeepCharacterExceptions.txt`, `resources/opencc_python/opencc.py`, Jieba phrase loading, Wikipedia / zhconv regional-word rules
   - Other: dialog layout, dictionary-manager windows, UI language, packaging, MobileRead notes, plugin version banners
5. If the user asked only for recent changes, do not edit conversion files.

## Lexicon date

The conversion window and the dictionary window show this date beside the OpenCC version. `LEXICON_UPDATED` is that date, in `YYYY-MM-DD`.

Set `LEXICON_UPDATED` to the day the conversion data or conversion rules changed when any of these moved:

- Bundled OpenCC dictionaries or configs
- Developer overlays listed above
- Conversion, segmentation, keep-character, Jieba, or regional-word logic that changes output

Leave `LEXICON_UPDATED` unchanged when only the plugin version, UI, packaging, docs, or MobileRead text changed.

If conversion data or rules changed on a later calendar day than `LEXICON_UPDATED`, update the date to that later day. If they changed today and the date is already today, leave it.

Do not change `PLUGIN_ABOUT_LAST_UPDATED` for a lexicon-only change unless the user asks to refresh the About recent-update line. That About date usually moves with `/upgrade-version`.

## About recent-update text

The About line is `About whats new` in `i18n.py`, `i18n_ja.py`, and `i18n_vi.py`. Keep it short and user-facing.

- One or two plain sentences. A lexicon change can say the conversion lexicon was upgraded.
- Do not list detailed conversion examples, such as which character or font form was replaced.
- Do not mention Nowtiny promotion, other Nowtiny tools, or added suggested-app cards.
- Fill `en`, `zh-Hans`, `zh-Hant`, `ja`, and `vi`. Hong Kong UI follows the Taiwan string.

After a date change, confirm the label with the same helpers the conversion window uses: `format_opencc_dict_version_label()` in `library_flow.py`.

## After the report

Rewrite **Last report**: check date, pushed commit and version, working-tree version, `LEXICON_UPDATED`, the conversion-window label, and the recent conversion work.

Tell the user the plugin version, what changed recently, whether the lexicon date moved, and what is still only local. If nothing conversion-related changed and the date is already current, say that.
