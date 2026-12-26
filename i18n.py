# -*- coding: utf-8 -*-

__license__ = 'GPL v3'

# UI language: 0=English, 1=Simplified Chinese, 2=Traditional (Taiwan),
# 3=Traditional (Hong Kong), 4=Japanese, 5=Vietnamese.
# Saved prefs store the integer. New languages stay at the end so 0–3 do not move.
# All user-visible strings must use _('msgid') or ngettext() from this module.
UI_LANG_EN = 0
UI_LANG_ZH_CN = 1
UI_LANG_ZH_TW = 2
UI_LANG_ZH_HK = 3
UI_LANG_JA = 4
UI_LANG_VI = 5

UI_LANG_CODES = ('en', 'zh_CN', 'zh_TW', 'zh_HK', 'ja', 'vi')
_UI_LANGS = frozenset((
    UI_LANG_EN, UI_LANG_ZH_CN, UI_LANG_ZH_TW, UI_LANG_ZH_HK,
    UI_LANG_JA, UI_LANG_VI,
))
TRADITIONAL_UI_LANGS = frozenset((UI_LANG_ZH_TW, UI_LANG_ZH_HK))

# Taiwan → Hong Kong UI wording (applied to zh_TW strings for UI_LANG_ZH_HK).
_HK_WORD_REPLACEMENTS = (
    ('網路', '網絡'),
    ('軟體', '軟件'),
    ('臺灣', '台灣'),
    ('打印', '列印'),
    ('印出', '列印'),
    ('視頻', '影片'),
    ('這裡', '這裏'),
    ('那里', '那裏'),
    ('哪裡', '哪裏'),
)

_current_ui_lang = UI_LANG_EN


def _T(en, zh_cn, zh_tw, zh_hk=None):
    if zh_hk is None:
        zh_hk = zh_tw
    return {
        UI_LANG_EN: en,
        UI_LANG_ZH_CN: zh_cn,
        UI_LANG_ZH_TW: zh_tw,
        UI_LANG_ZH_HK: zh_hk,
    }


def _traditional_chinese_for_hong_kong(text):
    for old, new in _HK_WORD_REPLACEMENTS:
        text = text.replace(old, new)
    return text


def _load_extra_catalogs():
    '''Japanese and Vietnamese overlays, keyed by the English msgid.'''
    try:
        from calibre_plugins.chinese_text_conversion.i18n_ja import MESSAGES as ja
        from calibre_plugins.chinese_text_conversion.i18n_vi import MESSAGES as vi
    except ImportError:
        from i18n_ja import MESSAGES as ja
        from i18n_vi import MESSAGES as vi
    return ja, vi


def _finalize_message_catalog():
    ja, vi = _load_extra_catalogs()
    for key, entry in _MESSAGES.items():
        entry[UI_LANG_ZH_HK] = _traditional_chinese_for_hong_kong(
            entry[UI_LANG_ZH_TW])
        # Missing overlay entries stay in English. Chinese sample glyphs
        # (quote demos, title-suffix markers) are left that way on purpose.
        entry[UI_LANG_JA] = ja.get(key, entry[UI_LANG_EN])
        entry[UI_LANG_VI] = vi.get(key, entry[UI_LANG_EN])


# English msgid -> per-language string
_MESSAGES = {
    'Chinese Conversion': _T('Chinese Conversion', '简繁中文转换', '簡繁中文轉換'),
    # Plugin catalog metadata (English defaults; mirrors __init__.py for calibre / MobileRead)
    'Plugin catalog name': _T(
        'Chinese Conversion',
        'Chinese Conversion · 简繁转换',
        'Chinese Conversion · 簡繁轉換'),
    'Plugin catalog description': _T(
        'Offline ebook conversion powered by OpenCC, with an optional ZhConvert online '
        'short-text tool. Community-maintained.',
        '基于 OpenCC 的离线电子书简繁转换，并提供可选的繁化姬在线短文本工具。社区维护版本。',
        '基於 OpenCC 的離線電子書簡繁轉換，並提供可選的繁化姬線上短文字工具。社群維護版本。'),
    'Plugin catalog author': _T(
        'Sheldon (community fork of Hopkins1)',
        'Sheldon（Hopkins1 社区分支维护）',
        'Sheldon（Hopkins1 社群分支維護）'),
    'Plugin catalog released': _T(
        'Released: 25 Dec, 2026',
        '发布：2026年12月25日',
        '發佈：2026年12月25日'),
    'Plugin catalog calibre requirement': _T(
        'Requires calibre 6.0.0 or later',
        '需要 calibre 6.0.0 或更高版本',
        '需要 calibre 6.0.0 或更高版本'),
    'Plugin catalog platforms': _T(
        'Platforms: linux, osx, windows',
        '平台：linux、osx、windows',
        '平台：linux、osx、windows'),
    'Brand dialog tagline': _T(
        'Offline ebook conversion, with an optional online short-text tool',
        '离线电子书简繁转换，并提供可选在线短文本工具',
        '離線電子書簡繁轉換，並提供可選線上短文字工具'),
    'Chinese Punctuation': _T('Chinese Punctuation', '中文标点', '中文標點'),
    'Interface Language:': _T('Interface Language:', '界面语言：', '介面語言：'),
    'English': _T('English', 'English', 'English'),
    'Simplified Chinese': _T('Simplified Chinese', '简体中文', '簡體中文'),
    'Traditional Chinese': _T('Traditional Chinese', '繁体中文', '繁體中文'),
    'Taiwan Chinese': _T('Taiwan Chinese', '台湾化', '台灣化'),
    'Hong Kong Chinese': _T('Hong Kong Chinese', '香港化', '香港化'),
    'Mainland China Chinese': _T('Mainland China Chinese', '中国化', '中國化'),
    'Wiki Traditional Chinese': _T('Wiki Traditional Chinese', '维基繁体化', '維基繁體化'),
    'Wiki Simplified Chinese': _T('Wiki Simplified Chinese', '维基简体化', '維基簡體化'),
    'ZhConvert mode Traditional': _T(
        'Traditional Chinese (general)', '繁体中文（通用）', '繁體中文（通用）'),
    'ZhConvert mode Simplified': _T(
        'Simplified Chinese (general)', '简体中文（通用）', '簡體中文（通用）'),
    'ZhConvert mode Taiwan': _T(
        'Traditional Chinese (Taiwan)', '繁体中文（台湾）', '繁體中文（臺灣）'),
    'ZhConvert mode Hong Kong': _T(
        'Traditional Chinese (Hong Kong)', '繁体中文（香港）', '繁體中文（香港）'),
    'ZhConvert mode Mainland': _T(
        'Simplified Chinese (Mainland)', '简体中文（大陆）', '簡體中文（大陸）'),
    'ZhConvert mode Wiki Traditional': _T(
        'Traditional Chinese (Wiki)', '繁体中文（维基）', '繁體中文（維基）'),
    'ZhConvert mode Wiki Simplified': _T(
        'Simplified Chinese (Wiki)', '简体中文（维基）', '簡體中文（維基）'),
    'ZhConvert online short-text conversion': _T(
        'ZhConvert online short-text conversion',
        '繁化姬在线短文本转换',
        '繁化姬線上短文字轉換'),
    'Convert selected books': _T(
        'Convert selected books', '转换所选书籍', '轉換所選書籍'),
    'Minimal conversion': _T(
        'Convert with minimal config', '极简配置后转换', '極簡設定後轉換'),
    'Minimal config': _T('Minimal config', '极简配置', '極簡設定'),
    'Max config': _T('Max config', '完整配置', '完整設定'),
    'Minimal conversion hint': _T(
        'Choose the script and the text direction. The other settings stay the same as the full config.',
        '只选简繁和文字方向。其他设置与完整配置相同。',
        '只選簡繁和文字方向。其他設定與完整設定相同。'),
    'To Simplified': _T('To Simplified', '转为简体', '轉為簡體'),
    'To Traditional': _T('To Traditional', '转为繁体', '轉為繁體'),
    'No changes': _T('No changes', '不更改', '不變更'),
    'OpenCC dictionaries': _T(
        'Custom dictionaries', '自定义字典', '自訂字典'),
    'Plugin version: {}': _T(
        'Plugin version: {}',
        '插件版本：{}',
        '外掛版本：{}'),
    'OpenCC dictionary version: {}': _T(
        'OpenCC dictionaries: {}',
        'OpenCC 词库：{}',
        'OpenCC 詞庫：{}'),
    'Rules updated {}': _T(
        'Rules updated {}',
        '规则更新于 {}',
        '規則更新於 {}'),
    'OpenCC dictionary version with local: {0} + {1} files ({2})': _T(
        'OpenCC dictionaries: {0} + local ({1} files: {2})',
        'OpenCC 词库：{0} + 本地（{1} 个文件：{2}）',
        'OpenCC 詞庫：{0} + 本機（{1} 個檔案：{2}）'),
    'OpenCC dictionary version with custom': _T(
        'OpenCC dictionaries: {}, with your custom changes',
        'OpenCC 词库：{}，已使用你的自定义修改',
        'OpenCC 詞庫：{}，已使用你的自訂修改'),
    'Local OpenCC dictionaries: {}': _T(
        'Local OpenCC dictionaries: {}',
        '本地 OpenCC 词库：{}',
        '本機 OpenCC 詞庫：{}'),
    'OpenCC dictionaries intro': _T(
        'This is a bundled OpenCC word list. It comes from OpenCC, maintained by BYVoid: '
        'https://github.com/BYVoid/OpenCC. If you edit and save it, conversion uses your local copy. '
        'Lines that start with # are notes and are not used when converting.',
        '这里是 OpenCC 内置词库。来源是 OpenCC，维护者为 BYVoid：'
        'https://github.com/BYVoid/OpenCC。修改并保存后，转换会改用你保存的本地副本。'
        '以 # 开头的行只是说明，不会用于转换。',
        '這裡是 OpenCC 內建詞庫。來源是 OpenCC，維護者為 BYVoid：'
        'https://github.com/BYVoid/OpenCC。修改並儲存後，轉換會改用你儲存的本機副本。'
        '以 # 開頭的行只是說明，不會用於轉換。'),
    'Plugin phrase list intro': _T(
        'This is the plugin phrase list. The developer maintains it, and only this plugin uses it. '
        'It supplies simplified-to-traditional words that OpenCC does not yet cover, and it stays mutually exclusive with OpenCC. '
        'When a later OpenCC update already gives the same result, that row is removed, so this list gets shorter as OpenCC grows. '
        'If you edit and save it, conversion uses your local copy. '
        'Lines that start with # are notes and are not used when converting.',
        '这里是本插件补充词组。由开发者维护，仅用于本插件。'
        '本表用来补上 OpenCC 尚未收录的简体转繁体词，并与 OpenCC 保持互斥。'
        '以后 OpenCC 更新并已能得到同样结果时，对应条目会从本表去掉，所以 OpenCC 越完整，本表越短。'
        '修改并保存后，转换会改用你保存的本地副本。'
        '以 # 开头的行只是说明，不会用于转换。',
        '這裡是本外掛補充詞組。由開發者維護，僅用於本外掛。'
        '本表用來補上 OpenCC 尚未收錄的簡體轉繁體詞，並與 OpenCC 保持互斥。'
        '以後 OpenCC 更新並已能得到同樣結果時，對應條目會從本表去掉，所以 OpenCC 越完整，本表越短。'
        '修改並儲存後，轉換會改用你儲存的本機副本。'
        '以 # 開頭的行只是說明，不會用於轉換。'),
    'Plugin simplified phrase list intro': _T(
        'This is the plugin simplified phrase list. The developer maintains it, and only this plugin uses it. '
        'It supplies traditional-to-simplified words that OpenCC does not yet cover, and it stays mutually exclusive with OpenCC. '
        'When a later OpenCC update already gives the same result, that row is removed, so this list gets shorter as OpenCC grows. '
        'If you edit and save it, conversion uses your local copy. '
        'Lines that start with # are notes and are not used when converting.',
        '这里是本插件简体补充词组。由开发者维护，仅用于本插件。'
        '本表用来补上 OpenCC 尚未收录的繁体转简体词，并与 OpenCC 保持互斥。'
        '以后 OpenCC 更新并已能得到同样结果时，对应条目会从本表去掉，所以 OpenCC 越完整，本表越短。'
        '修改并保存后，转换会改用你保存的本地副本。'
        '以 # 开头的行只是说明，不会用于转换。',
        '這裡是本外掛簡體補充詞組。由開發者維護，僅用於本外掛。'
        '本表用來補上 OpenCC 尚未收錄的繁體轉簡體詞，並與 OpenCC 保持互斥。'
        '以後 OpenCC 更新並已能得到同樣結果時，對應條目會從本表去掉，所以 OpenCC 越完整，本表越短。'
        '修改並儲存後，轉換會改用你儲存的本機副本。'
        '以 # 開頭的行只是說明，不會用於轉換。'),
    'Kept characters intro': _T(
        'This is the keep-character list. The developer maintains it, and only this plugin uses it. '
        'It is not an OpenCC dictionary. A character here stays the same unless a listed word converts it. '
        'If you edit and save it, conversion uses your local copy.',
        '这里是未列入词组则保持原字。由开发者维护，仅用于本插件。'
        '这不是 OpenCC 原有词库。表中的字默认保持原样，只有列入词组的词才会转换。'
        '修改并保存后，转换会改用你保存的本地副本。',
        '這裡是未列入詞組則保持原字。由開發者維護，僅用於本外掛。'
        '這不是 OpenCC 原有詞庫。表中的字預設保持原樣，只有列入詞組的詞才會轉換。'
        '修改並儲存後，轉換會改用你儲存的本機副本。'),
    'Kept-character exceptions intro': _T(
        'This is the exception list for kept characters. The developer maintains it, and only this plugin uses it. '
        'It is not an OpenCC dictionary. Words here still convert, for example 模范 becomes 模範, 干部 becomes 幹部, and 日光岩 becomes 日光巖. '
        'If you edit and save it, conversion uses your local copy.',
        '这里是仍需转换这些字的词。由开发者维护，仅用于本插件。'
        '这不是 OpenCC 原有词库。本表列出的词仍会转换，例如模范转为模範，干部转为幹部，日光岩转为日光巖。'
        '修改并保存后，转换会改用你保存的本地副本。',
        '這裡是仍需轉換這些字的詞。由開發者維護，僅用於本外掛。'
        '這不是 OpenCC 原有詞庫。本表列出的詞仍會轉換，例如模范轉為模範，干部轉為幹部，日光岩轉為日光巖。'
        '修改並儲存後，轉換會改用你儲存的本機副本。'),
    'Dictionary tip': _T('Tip', '提示', '提示'),
    'Dictionary tip hint': _T(
        'Show the notes for the selected dictionary.',
        '查看当前所选字典的说明。',
        '查看目前所選字典的說明。'),
    'Dictionary comment lines hint': _T(
        'Gray lines that start with # are notes only. They are not used when converting. '
        'Delete the # at the start of a line to turn that line on.',
        '灰色、以 # 开头的行只是说明，不会用于转换。删掉行首的 #，这一行才会生效。',
        '灰色、以 # 開頭的行只是說明，不會用於轉換。刪掉行首的 #，這一行才會生效。'),
    'UserPhrases.txt template': _T(
        '# UserPhrases.txt — custom dictionary file (highest priority)\n'
        '#\n'
        '# One pair per line.\n'
        '# Between the two words press Tab (the Tab key), not Space.\n'
        '# A space between source and target does nothing.\n'
        '# Several targets: source<TAB>targetA targetB\n'
        '#\n'
        '# Example (the gap is a Tab, not spaces):\n'
        '# 服务器\t伺服器\n'
        '#\n'
        '# Remove the leading # for a line to take effect.\n'
        '# Delete custom data clears this file.\n',
        '# UserPhrases.txt — 自定义字典文件（转换和分词时优先级最高）\n'
        '#\n'
        '# 每行一组对应关系。\n'
        '# 两个词中间请按 Tab 键，不要按空格。\n'
        '# 源词和目标词之间用空格无效。\n'
        '# 多个候选目标时，才在目标词之间用空格：源词<TAB>目标A 目标B\n'
        '#\n'
        '# 示例（中间空隙是 Tab，不是空格）：\n'
        '# 服务器\t伺服器\n'
        '#\n'
        '# 去掉行首的 # 才会生效。\n'
        '# 点「删除自定义数据」会清空本文件。\n',
        '# UserPhrases.txt — 自訂字典檔（轉換與分詞時優先級最高）\n'
        '#\n'
        '# 每行一組對應關係。\n'
        '# 兩個詞中間請按 Tab 鍵，不要按空白鍵。\n'
        '# 源詞和目標詞之間用空白無效。\n'
        '# 多個候選目標時，才在目標詞之間用空白：源詞<TAB>目標A 目標B\n'
        '#\n'
        '# 示例（中間空隙是 Tab，不是空白）：\n'
        '# 服务器\t伺服器\n'
        '#\n'
        '# 去掉行首的 # 才會生效。\n'
        '# 點「刪除自訂資料」會清空本檔案。\n'),
    '{} (bundled)': _T('{} (bundled)', '{}（内置）', '{}（內建）'),
    '{} (local)': _T('{} (local)', '{}（本地）', '{}（本機）'),
    '{} (custom)': _T('{} (custom)', '{}（已自定义）', '{}（已自訂）'),
    '{} (custom dictionary file)': _T(
        '{} (custom dictionary file)',
        '{}（自定义字典文件）',
        '{}（自訂字典檔）'),
    'Bundled OpenCC: {} ({})': _T(
        'Bundled OpenCC dictionaries: {} ({})',
        '内置 OpenCC 词库：{}（{}）',
        '內建 OpenCC 詞庫：{}（{}）'),
    'Built-in dictionaries: {}': _T(
        'Built-in dictionaries: {}',
        '内置词库：{}',
        '內建詞庫：{}'),
    'Dictionary name custom phrases': _T(
        'My phrases', '我的词组', '我的詞組'),
    'Dictionary name plugin phrases': _T(
        'Plugin phrase list',
        '本插件补充词组',
        '本外掛補充詞組'),
    'Dictionary name plugin simplified phrases': _T(
        'Plugin simplified phrase list',
        '本插件简体补充词组',
        '本外掛簡體補充詞組'),
    'Dictionary name kept characters': _T(
        'Characters kept unless listed',
        '未列入词组则保持原字',
        '未列入詞組則保持原字'),
    'Dictionary name kept-character exceptions': _T(
        'Words that still convert those characters',
        '仍需转换这些字的词',
        '仍需轉換這些字的詞'),
    'Dictionary name s2t phrases': _T(
        'Simplified to Traditional phrases',
        '简体转繁体词组',
        '簡體轉繁體詞組'),
    'Dictionary name regional phrases': _T(
        'Regional phrases', '地区惯用词', '地區慣用詞'),
    'Dictionary name s2t characters': _T(
        'Simplified to Traditional characters',
        '简体转繁体用字',
        '簡體轉繁體用字'),
    'Dictionary name t2s phrases': _T(
        'Traditional to Simplified phrases',
        '繁体转简体词组',
        '繁體轉簡體詞組'),
    'Dictionary name t2s characters': _T(
        'Traditional to Simplified characters',
        '繁体转简体用字',
        '繁體轉簡體用字'),
    'Dictionary name t2s extra characters': _T(
        'Extra Traditional to Simplified characters',
        '繁体转简体补充用字',
        '繁體轉簡體補充用字'),
    'Dictionary name Taiwan phrases': _T(
        'Taiwan phrases', '台湾用词', '臺灣用詞'),
    'Dictionary name Taiwan phrases reverse': _T(
        'Taiwan phrases, reverse', '台湾用词（反向）', '臺灣用詞（反向）'),
    'Dictionary name Taiwan variants': _T(
        'Taiwan character variants', '台湾字形', '臺灣字形'),
    'Dictionary name Taiwan variant phrases': _T(
        'Taiwan variant phrases', '台湾字形词组', '臺灣字形詞組'),
    'Dictionary name Taiwan variants reverse': _T(
        'Taiwan character variants, reverse',
        '台湾字形（反向）',
        '臺灣字形（反向）'),
    'Dictionary name Taiwan variant phrases reverse': _T(
        'Taiwan variant phrases, reverse',
        '台湾字形词组（反向）',
        '臺灣字形詞組（反向）'),
    'Dictionary name Hong Kong phrases': _T(
        'Hong Kong phrases', '香港用词', '香港用詞'),
    'Dictionary name Hong Kong phrases reverse': _T(
        'Hong Kong phrases, reverse', '香港用词（反向）', '香港用詞（反向）'),
    'Dictionary name Hong Kong variants': _T(
        'Hong Kong character variants', '香港字形', '香港字形'),
    'Dictionary name Hong Kong variant phrases': _T(
        'Hong Kong variant phrases', '香港字形词组', '香港字形詞組'),
    'Dictionary name Hong Kong variants reverse': _T(
        'Hong Kong character variants, reverse',
        '香港字形（反向）',
        '香港字形（反向）'),
    'Dictionary name Hong Kong variant phrases reverse': _T(
        'Hong Kong variant phrases, reverse',
        '香港字形词组（反向）',
        '香港字形詞組（反向）'),
    'Dictionary name Japanese characters': _T(
        'Japanese new-form characters', '日本新字体', '日本新字體'),
    'Dictionary name Japanese phrases': _T(
        'Japanese new-form phrases', '日本新字体词组', '日本新字體詞組'),
    'Dictionary name Japanese characters reverse': _T(
        'Japanese new-form characters, reverse',
        '日本新字体（反向）',
        '日本新字體（反向）'),
    'Dictionary name compatibility characters': _T(
        'Compatibility characters', '兼容用字', '相容用字'),
    'Dictionary header plugin phrases': _T(
        '# Plugin phrase list. Maintained by the developer, and used only in this plugin.\n'
        '# This list supplies simplified-to-traditional words that OpenCC does not yet cover.\n'
        '# It stays mutually exclusive with OpenCC: a word stays here only while OpenCC still converts it differently.\n'
        '# When a later OpenCC update already gives the same result, that row is removed, so this list gets shorter as OpenCC grows.\n'
        '# Examples: 英里 stays 英里, 洋面 stays 洋面, 书云 becomes 書云.\n'
        '# My phrases win over this list. Put a Tab between the two words, not a space.\n'
        '# Lines starting with # are notes and are not used for conversion.\n',
        '# 本插件补充词组。由开发者维护，仅用于本插件。\n'
        '# 本表用来补上 OpenCC 尚未收录的简体转繁体词。\n'
        '# 本表与 OpenCC 互斥：只有 OpenCC 仍会转成不同写法的词，才留在本表。\n'
        '# 以后 OpenCC 更新并已能得到同样结果时，对应条目会从本表去掉，所以 OpenCC 越完整，本表越短。\n'
        '# 例如：英里仍作英里，洋面仍作洋面，书云转为書云。\n'
        '# 我的词组优先于本表。两个词中间请按 Tab 键，不要按空格。\n'
        '# 以 # 开头的行只是说明，不会用于转换。\n',
        '# 本外掛補充詞組。由開發者維護，僅用於本外掛。\n'
        '# 本表用來補上 OpenCC 尚未收錄的簡體轉繁體詞。\n'
        '# 本表與 OpenCC 互斥：只有 OpenCC 仍會轉成不同寫法的詞，才留在本表。\n'
        '# 以後 OpenCC 更新並已能得到同樣結果時，對應條目會從本表去掉，所以 OpenCC 越完整，本表越短。\n'
        '# 例如：英里仍作英里，洋面仍作洋面，書云轉為書云。\n'
        '# 我的詞組優先於本表。兩個詞中間請按 Tab 鍵，不要按空白鍵。\n'
        '# 以 # 開頭的行只是說明，不會用於轉換。\n'),
    'Dictionary header plugin simplified phrases': _T(
        '# Plugin simplified phrase list. Maintained by the developer, and used only in this plugin.\n'
        '# This list supplies traditional-to-simplified words that OpenCC does not yet cover.\n'
        '# It stays mutually exclusive with OpenCC: a word stays here only while OpenCC still converts it differently.\n'
        '# When a later OpenCC update already gives the same result, that row is removed, so this list gets shorter as OpenCC grows.\n'
        '# Missing characters: 牠 becomes 它, 囓 becomes 啮, 暱 becomes 昵, 瞇 becomes 眯.\n'
        '# Missing Taiwan terms: 遊標 becomes 光标, 行銷 becomes 营销.\n'
        '# Particle and split words: 瞭 becomes 了, 彷彿 becomes 仿佛, 復甦 becomes 复苏, 憑藉 becomes 凭借.\n'
        '# My phrases win over this list. Put a Tab between the two words, not a space.\n'
        '# Lines starting with # are notes and are not used for conversion.\n',
        '# 本插件简体补充词组。由开发者维护，仅用于本插件。\n'
        '# 本表用来补上 OpenCC 尚未收录的繁体转简体词。\n'
        '# 本表与 OpenCC 互斥：只有 OpenCC 仍会转成不同写法的词，才留在本表。\n'
        '# 以后 OpenCC 更新并已能得到同样结果时，对应条目会从本表去掉，所以 OpenCC 越完整，本表越短。\n'
        '# 缺字：牠转为它，囓转为啮，暱转为昵，瞇转为眯。\n'
        '# 缺台湾词：遊標转为光标，行銷转为营销。\n'
        '# 助词/拆词：瞭转为了，彷彿转为仿佛，復甦转为复苏，憑藉转为凭借。\n'
        '# 我的词组优先于本表。两个词中间请按 Tab 键，不要按空格。\n'
        '# 以 # 开头的行只是说明，不会用于转换。\n',
        '# 本外掛簡體補充詞組。由開發者維護，僅用於本外掛。\n'
        '# 本表用來補上 OpenCC 尚未收錄的繁體轉簡體詞。\n'
        '# 本表與 OpenCC 互斥：只有 OpenCC 仍會轉成不同寫法的詞，才留在本表。\n'
        '# 以後 OpenCC 更新並已能得到同樣結果時，對應條目會從本表去掉，所以 OpenCC 越完整，本表越短。\n'
        '# 缺字：牠轉為它，囓轉為啮，暱轉為昵，瞇轉為眯。\n'
        '# 缺臺灣詞：遊標轉為光标，行銷轉為营销。\n'
        '# 助詞/拆詞：瞭轉為了，彷彿轉為仿佛，復甦轉為复苏，憑藉轉為凭借。\n'
        '# 我的詞組優先於本表。兩個詞中間請按 Tab 鍵，不要按空白鍵。\n'
        '# 以 # 開頭的行只是說明，不會用於轉換。\n'),
    'Dictionary header kept characters': _T(
        '# Characters kept unless listed. Maintained by the developer, and used only in this plugin.\n'
        '# This is not an OpenCC dictionary. A character here stays the same unless a listed word converts it.\n'
        '# The characters are 范, 岳, 征, 干, and 岩. Names and titles such as 范仲淹, 长征, 长干行, and 岩田聪 stay unchanged.\n'
        '# Words that still convert are in “Words that still convert those characters”. My phrases win over this list.\n'
        '# Lines starting with # are notes and are not used for conversion.\n',
        '# 未列入词组则保持原字。由开发者维护，仅用于本插件。\n'
        '# 这不是 OpenCC 原有词库。表中的字默认保持原样，只有列入词组的词才会转换。\n'
        '# 目前有“范”“岳”“征”“干”“岩”。范仲淹、长征、长干行、岩田聪这类写法仍用原字。\n'
        '# 仍需转换的词在“仍需转换这些字的词”。我的词组优先于本表。\n'
        '# 以 # 开头的行只是说明，不会用于转换。\n',
        '# 未列入詞組則保持原字。由開發者維護，僅用於本外掛。\n'
        '# 這不是 OpenCC 原有詞庫。表中的字預設保持原樣，只有列入詞組的詞才會轉換。\n'
        '# 目前有「范」「岳」「征」「干」「岩」。范仲淹、長征、長干行、岩田聰這類寫法仍用原字。\n'
        '# 仍需轉換的詞在「仍需轉換這些字的詞」。我的詞組優先於本表。\n'
        '# 以 # 開頭的行只是說明，不會用於轉換。\n'),
    'Dictionary header kept-character exceptions': _T(
        '# Words that still convert those characters. Maintained by the developer, and used only in this plugin.\n'
        '# This is not an OpenCC dictionary. The keep-character rule leaves 范, 岳, 征, 干, and 岩 unchanged, except for the words in this list.\n'
        '# Examples: 模范 becomes 模範, 干部 becomes 幹部, 日光岩 becomes 日光巖.\n'
        '# My phrases win over this list. Put a Tab between the two words, not a space.\n'
        '# Lines starting with # are notes and are not used for conversion.\n',
        '# 仍需转换这些字的词。由开发者维护，仅用于本插件。\n'
        '# 这不是 OpenCC 原有词库。保持原字的规则会让范、岳、征、干、岩保持原样，只有本表列出的词才会改写。\n'
        '# 例如：模范转为模範，干部转为幹部，日光岩转为日光巖。\n'
        '# 我的词组优先于本表。两个词中间请按 Tab 键，不要按空格。\n'
        '# 以 # 开头的行只是说明，不会用于转换。\n',
        '# 仍需轉換這些字的詞。由開發者維護，僅用於本外掛。\n'
        '# 這不是 OpenCC 原有詞庫。保持原字的規則會讓范、岳、征、干、岩保持原樣，只有本表列出的詞才會改寫。\n'
        '# 例如：模范轉為模範，干部轉為幹部，日光岩轉為日光巖。\n'
        '# 我的詞組優先於本表。兩個詞中間請按 Tab 鍵，不要按空白鍵。\n'
        '# 以 # 開頭的行只是說明，不會用於轉換。\n'),
    'Dictionary header OpenCC source': _T(
        '# This list comes from OpenCC.\n'
        '# Maintainer: BYVoid\n'
        '# Repository: https://github.com/BYVoid/OpenCC\n'
        '# License: Apache-2.0\n'
        '# If you edit and save it, conversion uses your local copy.\n'
        '# Lines starting with # are notes and are not used for conversion.\n',
        '# 本表来自 OpenCC。\n'
        '# 维护者：BYVoid\n'
        '# 仓库：https://github.com/BYVoid/OpenCC\n'
        '# 许可证：Apache-2.0\n'
        '# 修改并保存后，转换会改用你保存的本地副本。\n'
        '# 以 # 开头的行只是说明，不会用于转换。\n',
        '# 本表來自 OpenCC。\n'
        '# 維護者：BYVoid\n'
        '# 倉庫：https://github.com/BYVoid/OpenCC\n'
        '# 授權條款：Apache-2.0\n'
        '# 修改並儲存後，轉換會改用你儲存的本機副本。\n'
        '# 以 # 開頭的行只是說明，不會用於轉換。\n'),
    'Dictionary header OpenCC generated phrases': _T(
        '# This list comes from OpenCC. OpenCC generates it from the Hong Kong and Taiwan phrase lists.\n'
        '# Maintainer: BYVoid\n'
        '# Repository: https://github.com/BYVoid/OpenCC\n'
        '# License: Apache-2.0\n'
        '# If you edit and save it, conversion uses your local copy.\n'
        '# Lines starting with # are notes and are not used for conversion.\n',
        '# 本表来自 OpenCC，由 OpenCC 根据香港和台湾词表生成。\n'
        '# 维护者：BYVoid\n'
        '# 仓库：https://github.com/BYVoid/OpenCC\n'
        '# 许可证：Apache-2.0\n'
        '# 修改并保存后，转换会改用你保存的本地副本。\n'
        '# 以 # 开头的行只是说明，不会用于转换。\n',
        '# 本表來自 OpenCC，由 OpenCC 根據香港和臺灣詞表產生。\n'
        '# 維護者：BYVoid\n'
        '# 倉庫：https://github.com/BYVoid/OpenCC\n'
        '# 授權條款：Apache-2.0\n'
        '# 修改並儲存後，轉換會改用你儲存的本機副本。\n'
        '# 以 # 開頭的行只是說明，不會用於轉換。\n'),
    'Dictionary header OpenCC compatibility characters': _T(
        '# This list comes from OpenCC. The character data is from the Unicode Consortium.\n'
        '# Unicode data: https://www.unicode.org/Public/UCD/latest/ucd/UnicodeData.txt\n'
        '# OpenCC maintainer: BYVoid\n'
        '# OpenCC repository: https://github.com/BYVoid/OpenCC\n'
        '# License: Apache-2.0\n'
        '# If you edit and save it, conversion uses your local copy.\n'
        '# Lines starting with # are notes and are not used for conversion.\n',
        '# 本表来自 OpenCC。其中的字形数据来自 Unicode 联盟。\n'
        '# Unicode 数据：https://www.unicode.org/Public/UCD/latest/ucd/UnicodeData.txt\n'
        '# OpenCC 维护者：BYVoid\n'
        '# OpenCC 仓库：https://github.com/BYVoid/OpenCC\n'
        '# 许可证：Apache-2.0\n'
        '# 修改并保存后，转换会改用你保存的本地副本。\n'
        '# 以 # 开头的行只是说明，不会用于转换。\n',
        '# 本表來自 OpenCC。其中的字形資料來自 Unicode 聯盟。\n'
        '# Unicode 資料：https://www.unicode.org/Public/UCD/latest/ucd/UnicodeData.txt\n'
        '# OpenCC 維護者：BYVoid\n'
        '# OpenCC 倉庫：https://github.com/BYVoid/OpenCC\n'
        '# 授權條款：Apache-2.0\n'
        '# 修改並儲存後，轉換會改用你儲存的本機副本。\n'
        '# 以 # 開頭的行只是說明，不會用於轉換。\n'),
    'Save local dictionary': _T(
        'Save custom dictionary', '保存自定义字典', '儲存自訂字典'),
    'Delete custom data': _T(
        'Delete custom data', '删除自定义数据', '刪除自訂資料'),
    'Open dictionary folder': _T(
        'Open dictionary folder', '打开自定义字典文件夹', '開啟自訂字典資料夾'),
    'Save changes to {}?': _T(
        'Save your changes to “{}”?',
        '要保存对「{}」的修改吗？',
        '要儲存對「{}」的修改嗎？'),
    'Restore the bundled OpenCC file for {}? Local edits will be discarded.': _T(
        'Remove your custom changes to “{}”? Conversion will use the built-in dictionary again.',
        '要删除「{}」的自定义修改吗？之后会重新使用内置词库。',
        '要刪除「{}」的自訂修改嗎？之後會重新使用內建詞庫。'),
    'Delete custom phrase data? The default instructions will be restored.': _T(
        'Delete custom phrase data? The default instructions will be restored.',
        '删除自定义词组数据？将恢复为当前语言的默认说明。',
        '刪除自訂詞組資料？將恢復為目前語言的預設說明。'),
    'Saved local dictionary: {}': _T(
        'Saved. Conversion will use your custom copy of “{}”.',
        '已保存。之后转换会使用「{}」的自定义内容。',
        '已儲存。之後轉換會使用「{}」的自訂內容。'),
    'Restored bundled dictionary: {}': _T(
        'Custom changes to “{}” were removed. The built-in dictionary is in use again.',
        '已删除「{}」的自定义修改，并重新使用内置词库。',
        '已刪除「{}」的自訂修改，並重新使用內建詞庫。'),
    'Custom data cleared. Default instructions restored.': _T(
        'Custom data cleared. The default instructions in the current language have been restored.',
        '已清空自定义数据，并恢复为当前语言的默认说明。',
        '已清空自訂資料，並恢復為目前語言的預設說明。'),
    'Could not save the local dictionary.': _T(
        'Could not save this dictionary. Please try again.',
        '这次没能保存，请再试一次。',
        '這次沒能儲存，請再試一次。'),
    'This dictionary is already using the bundled file.': _T(
        'This dictionary has no custom changes to remove.',
        '这份词库目前没有可删除的自定义修改。',
        '這份詞庫目前沒有可刪除的自訂修改。'),
    'Phrase direction s2t': _T(
        'Simplified → Traditional (general)',
        '简体 → 繁体（通用）',
        '簡體 → 繁體（通用）'),
    'Phrase direction s2tw': _T(
        'Simplified → Taiwan',
        '简体 → 台湾',
        '簡體 → 臺灣'),
    'Phrase direction s2hk': _T(
        'Simplified → Hong Kong',
        '简体 → 香港',
        '簡體 → 香港'),
    'Phrase direction t2s': _T(
        'Traditional → Simplified',
        '繁体 → 简体',
        '繁體 → 簡體'),
    'Phrase direction tw2s': _T(
        'Taiwan → Simplified',
        '台湾 → 简体',
        '臺灣 → 簡體'),
    'Phrase direction hk2s': _T(
        'Hong Kong → Simplified',
        '香港 → 简体',
        '香港 → 簡體'),
    'Phrase direction t2tw': _T(
        'Traditional → Taiwan',
        '繁体 → 台湾',
        '繁體 → 臺灣'),
    'Phrase direction t2hk': _T(
        'Traditional → Hong Kong',
        '繁体 → 香港',
        '繁體 → 香港'),
    'Custom phrases intro': _T(
        'Use this list to add your own phrase pairs. These pairs are used first during conversion. '
        'Choose a conversion direction, enter the original phrase and the target phrase, then click Add.',
        '这里用来添加你自己的词组，转换时会优先使用这些词组。'
        '选择转换方向，填写原词组和目标词组，然后点「添加」。',
        '這裡用來新增你自己的詞組，轉換時會優先使用這些詞組。'
        '選擇轉換方向，填寫原詞組和目標詞組，然後點「新增」。'),
    'Search custom phrases': _T(
        'Search added phrases',
        '搜索已添加的词组',
        '搜尋已新增的詞組'),
    'Search results': _T(
        'Search results',
        '搜索结果',
        '搜尋結果'),
    'Search all dictionaries': _T(
        'Search all dictionaries',
        '搜索全部字典',
        '搜尋全部字典'),
    'Search all dictionaries hint': _T(
        'Search every local dictionary, including built-in lists and your own phrases. All matching entries are shown.',
        '搜索全部本地字典，包括内置词库和你自己添加的词组。所有相符的条目都会列出。',
        '搜尋全部本機字典，包括內建詞庫和你自己新增的詞組。所有相符的條目都會列出。'),
    'Dictionary': _T('Dictionary', '字典', '字典'),
    'Dictionary search hits: {}': _T(
        '{} matching entries',
        '找到 {} 条相符条目',
        '找到 {} 條相符條目'),
    'Dictionary search no hits': _T(
        'No matching entries.',
        '没有找到相符的条目。',
        '沒有找到相符的條目。'),
    'Dictionary search blank hint': _T(
        'Type a character or word to search all dictionaries. Press Esc to leave the search box.',
        '输入一个字或词，即可搜索全部字典。按 Esc 可离开搜索框。',
        '輸入一個字或詞，即可搜尋全部字典。按 Esc 可離開搜尋框。'),
    'Conversion direction': _T(
        'Conversion direction', '转换方向', '轉換方向'),
    'Original phrase': _T(
        'Original phrase', '原词组', '原詞組'),
    'Target phrase': _T(
        'Target phrase', '目标词组', '目標詞組'),
    'Add phrase': _T('Add', '添加', '新增'),
    'Clear search input': _T('Clear input', '清空输入', '清空輸入'),
    'Swap phrase sides': _T('Swap', '交换', '交換'),
    'Swap phrase sides hint': _T(
        'Swap the original phrase and the target phrase.',
        '交换原词组和目标词组。',
        '交換原詞組和目標詞組。'),
    'Search add phrase hint': _T(
        'The searched word is filled in. Swap the two boxes if the direction is reversed, then add the pair.',
        '已填入刚才搜索的词。如果方向反了，可先交换左右两栏，再添加。',
        '已填入剛才搜尋的詞。如果方向反了，可先交換左右兩欄，再新增。'),
    'Update phrase': _T('Update', '更新', '更新'),
    'Delete phrase': _T('Delete', '删除', '刪除'),
    'This phrase is already added.': _T(
        'This phrase is already added.',
        '已经添加过该词组。',
        '已經新增過該詞組。'),
    'Enter both phrases.': _T(
        'Enter both the original phrase and the target phrase.',
        '请填写原词组和目标词组。',
        '請填寫原詞組和目標詞組。'),
    'Select a phrase to update.': _T(
        'Select a phrase in the list to update.',
        '请先在列表中选中要更新的词组。',
        '請先在列表中選取要更新的詞組。'),
    'Select a phrase to delete.': _T(
        'Select a phrase in the list to delete.',
        '请先在列表中选中要删除的词组。',
        '請先在列表中選取要刪除的詞組。'),
    'Clear custom phrases?': _T(
        'Remove all custom phrases? This cannot be undone.',
        '清除全部自定义词组？此操作无法撤销。',
        '清除全部自訂詞組？此操作無法還原。'),
    'No custom phrases to clear.': _T(
        'There are no custom phrases to remove.',
        '目前没有可清除的自定义词组。',
        '目前沒有可清除的自訂詞組。'),
    'Cleared custom phrases.': _T(
        'Your custom phrases were removed.',
        '已清除你的自定义词组。',
        '已清除你的自訂詞組。'),
    'Conversion mode:': _T('Conversion mode:', '转换模式：', '轉換模式：'),
    'Convert to:': _T('Convert to:', '转为：', '轉為：'),
    'Text to send:': _T('Text to send:', '要发送的文字：', '要傳送的文字：'),
    'Text to convert:': _T('Text to convert:', '要转换的文字：', '要轉換的文字：'),
    'Converted result:': _T('Converted result:', '转换结果：', '轉換結果：'),
    'Clear': _T('Clear', '清空', '清空'),
    'Copy result': _T('Copy result', '复制结果', '複製結果'),
    'Send for conversion': _T('Send for conversion', '发送转换', '傳送轉換'),
    'Convert': _T('Convert', '转换', '轉換'),
    'ZhConvert input byte count': _T(
        'UTF-8 size: {count} / {limit} bytes',
        'UTF-8 大小：{count} / {limit} 字节',
        'UTF-8 大小：{count} / {limit} 位元組'),
    'ZhConvert short-text intro': _T(
        'Convert short text with ZhConvert:',
        '使用繁化姬进行短文本转换：',
        '使用繁化姬進行短文字轉換：'),
    'ZhConvert footer note': _T(
        '<a href="{url}">ZhConvert</a> is an excellent online conversion tool '
        'with a free conversion API. This window is not an offline feature.',
        '<a href="{url}">繁化姬</a>是一个优秀的在线转换工具，同时提供了免费的转换 API，'
        '本工具为非离线功能。',
        '<a href="{url}">繁化姬</a>是一個優秀的線上轉換工具，同時提供了免費的轉換 API，'
        '本工具為非離線功能。'),
    'ZhConvert persistent privacy notice': _T(
        'Optional online tool: only text entered here is sent to a third-party service. '
        'This program uses the <a href="{url}">ZhConvert API</a>; commercial use of '
        'ZhConvert requires payment. Ebook conversion remains fully offline.',
        '可选在线工具：仅在此处输入的文字会发送给第三方服务。本程序使用'
        '<a href="{url}">繁化姬 API</a>；繁化姬商用必须付费。电子书转换仍完全离线。',
        '可選線上工具：僅在此處輸入的文字會傳送給第三方服務。本程式使用'
        '<a href="{url}">繁化姬 API</a>；繁化姬商用必須付費。電子書轉換仍完全離線。'),
    'Contacting ZhConvert…': _T(
        'Contacting ZhConvert…', '正在连接繁化姬…', '正在連線繁化姬…'),
    'ZhConvert result metadata': _T(
        'Mode: {converter} · Modules: {modules} · Dictionary: {revision}',
        '模式：{converter} · 模块：{modules} · 词库：{revision}',
        '模式：{converter} · 模組：{modules} · 詞庫：{revision}'),
    'ZhConvert result ready': _T(
        'Converted to {mode}.',
        '已转为{mode}。',
        '已轉為{mode}。'),
    'Enter text before sending.': _T(
        'Enter text before sending.', '请先输入要发送的文字。', '請先輸入要傳送的文字。'),
    'The selected conversion mode is not supported.': _T(
        'The selected conversion mode is not supported.',
        '不支持所选转换模式。', '不支援所選轉換模式。'),
    'The text is too long for this short-text tool.': _T(
        'The text is too long for this short-text tool.',
        '文字过长，超出短文本工具限制。', '文字過長，超出短文字工具限制。'),
    'ZhConvert is busy or rate-limiting requests. Please try again later.': _T(
        'ZhConvert is busy or rate-limiting requests. Please try again later.',
        '繁化姬正忙或限制了请求频率，请稍后再试。',
        '繁化姬正忙或限制了請求頻率，請稍後再試。'),
    'The ZhConvert request timed out.': _T(
        'The ZhConvert request timed out.', '繁化姬请求超时。', '繁化姬請求逾時。'),
    'Could not connect to ZhConvert. Check your network and try again.': _T(
        'Could not connect to ZhConvert. Check your network and try again.',
        '无法连接繁化姬，请检查网络后重试。',
        '無法連線繁化姬，請檢查網路後重試。'),
    'ZhConvert returned an HTTP error.': _T(
        'ZhConvert returned an HTTP error.',
        '繁化姬返回了 HTTP 错误。', '繁化姬傳回 HTTP 錯誤。'),
    'ZhConvert could not convert this text.': _T(
        'ZhConvert could not convert this text.',
        '繁化姬无法转换此文字。', '繁化姬無法轉換此文字。'),
    'ZhConvert returned an invalid response.': _T(
        'ZhConvert returned an invalid response.',
        '繁化姬返回了无效响应。', '繁化姬傳回無效回應。'),
    'An unexpected error occurred during online conversion.': _T(
        'An unexpected error occurred during online conversion.',
        '在线转换时发生意外错误。', '線上轉換時發生未預期的錯誤。'),
    'Traditional Chinese (Taiwan)': _T(
        'Traditional Chinese (Taiwan)',
        '繁体中文（台湾）',
        '繁體中文（臺灣）',
        '繁體中文（台灣）'),
    'Traditional Chinese (Hong Kong)': _T(
        'Traditional Chinese (Hong Kong)',
        '繁体中文（香港）',
        '繁體中文（香港）',
        '繁體中文（香港）'),
    'Update quotes: “ ”,‘ ’ -> 「 」,『 』': _T(
        'Update quotes: “ ”,‘ ’ -> 「 」,『 』',
        '更新引号：“ ”、‘ ’ → 「 」、『 』',
        '更新引號：“ ”、‘ ’ → 「 」、『 』'),
    'Update quotes: 「 」,『 』 -> “ ”,‘ ’': _T(
        'Update quotes: 「 」,『 』 -> “ ”,‘ ’',
        '更新引号：「 」、『 』 → “ ”、‘ ’',
        '更新引號：「 」、『 』 → “ ”、‘ ’'),
    'Conversion Direction': _T(
        'Set language conversion direction', '设置语言转换方向', '設定語言轉換方向'),
    'No Conversion': _T('No Conversion', '不转换', '不轉換'),
    'Traditional to Simplified': _T('Traditional to Simplified', '繁体转简体', '繁體轉簡體'),
    'Simplified to Traditional': _T('Simplified to Traditional', '简体转繁体', '簡體轉繁體'),
    'Traditional to Traditional': _T('Traditional to Traditional', '繁体转繁体', '繁體轉繁體'),
    'Traditional to Traditional help': _T(
        'Still traditional Chinese; adjusts character forms between regional varieties '
        '(Mainland, Hong Kong, Taiwan), including Hong Kong ↔ Taiwan.',
        '仍是繁体字，在不同地区繁体之间调整字形习惯（大陆/香港/台湾），含香港与台湾互转。',
        '仍是繁體字，在不同地區繁體之間調整字形習慣（大陸/香港/臺灣），含香港與臺灣互轉。'),
    'Script detect simplified': _T(
        'Detected Simplified Chinese.',
        '检测到简体中文。',
        '偵測到簡體中文。'),
    'Script detect traditional': _T(
        'Detected Traditional Chinese.',
        '检测到繁体中文。',
        '偵測到繁體中文。'),
    'Writing mode detect vertical': _T(
        'Detected vertical layout.',
        '检测到竖排。',
        '偵測到直排。'),
    'Writing mode detect horizontal': _T(
        'Detected horizontal layout.',
        '检测到横排。',
        '偵測到橫排。'),
    'Language Styles': _T('Set language styles', '设置语言风格', '設定語言風格'),
    'Input:': _T('Input:', '输入：', '輸入：'),
    'Output:': _T('Output:', '输出：', '輸出：'),
    'Mainland': _T(
        'Simplified Chinese (Mainland)',
        '简体中文（大陆）',
        '簡體中文（大陸）'),
    'Hong Kong': _T(
        'Traditional Chinese (Hong Kong)',
        '繁体中文（香港）',
        '繁體中文（香港）'),
    'Taiwan': _T(
        'Traditional Chinese (Taiwan)',
        '繁体中文（台湾）',
        '繁體中文（臺灣）'),
    'Japan': _T('Japan', '日本', '日本'),
    'Japanese Kanji': _T(
        'Japanese Kanji',
        '日本汉字',
        '日本漢字'),
    'Select the origin region of the input': _T(
        'Select the origin region of the input', '选择输入文本的来源地区', '選擇輸入文字的來源地區'),
    'Select the desired region of the output': _T(
        'Select the desired region of the output', '选择输出文本的目标地区', '選擇輸出文字的目標地區'),
    'Use output target phrases if possible': _T(
        'Replace with target-region wording',
        '替换为目标地区用词',
        '替換為目標地區用詞'),
    'Use target region phrases help': _T(
        'Replaces a whole word with the wording of the target region. '
        'Toward Taiwan, “软件” becomes “軟體”, and “程序” becomes “程式”.',
        '把整词换成目标地区的说法。转到台湾时，「软件」变成「軟體」，「程序」变成「程式」。',
        '把整詞換成目標地區的說法。轉到臺灣時，「软件」變成「軟體」，「程序」變成「程式」。'),
    'Check to allow region specific word replacements if available': _T(
        'Check to allow region specific word replacements if available',
        '勾选以在可用时进行地区惯用词语替换', '勾選以在可用時進行地區慣用詞語替換'),
    'Use Jieba segmentation (experimental)': _T(
        'Smarter word segmentation',
        '智能分词后再转换',
        '智慧分詞後再轉換'),
    'Use Jieba segmentation help': _T(
        'Splits the text into words before converting, so a word such as “王后” '
        'is less likely to be broken apart. The first run can be a little slower.',
        '先按词切开再转换，减少「王后」这类词被拆开。第一次会稍慢一点。',
        '先按詞切開再轉換，減少「王后」這類詞被拆開。第一次會稍慢一點。'),
    'OpenCC segmentation mode: {0}': _T(
        'OpenCC segmentation mode: {0}',
        'OpenCC 分词模式：{0}',
        'OpenCC 分詞模式：{0}'),
    'Segmentation: Jieba': _T(
        'Smarter word segmentation: Jieba',
        '智能分词后再转换：Jieba',
        '智慧分詞後再轉換：Jieba'),
    'Segmentation: OpenCC mmseg': _T(
        'Smarter word segmentation: OpenCC mmseg',
        '智能分词后再转换：OpenCC mmseg',
        '智慧分詞後再轉換：OpenCC mmseg'),
    'Jieba segmentation samples:': _T(
        'Word-segmentation samples:',
        '智能分词样例：',
        '智慧分詞樣例：'),
    'No Jieba segmentation samples recorded for this book.': _T(
        'No word-segmentation samples recorded for this book.',
        '本书未记录到智能分词样例。',
        '本書未記錄到智慧分詞樣例。'),
    '----Log Jieba samples begin----': _T(
        '----Log word-segmentation samples begin----',
        '----智能分词样例开始----',
        '----智慧分詞樣例開始----'),
    '----Log Jieba samples end----': _T(
        '----Log word-segmentation samples end----',
        '----智能分词样例结束----',
        '----智慧分詞樣例結束----'),
    'Use Jieba segmentation before OpenCC conversion (Default: False)': _T(
        'Smarter word segmentation before OpenCC (Default: on)',
        '智能分词后再转换（默认：开）',
        '智慧分詞後再轉換（預設：開）'),
    'MediaWiki post-processing': _T(
        'Wikipedia regional words',
        '维基地区用词',
        '維基地區用詞'),
    'MediaWiki post-processing help': _T(
        'Adds regional words used on Wikipedia for Taiwan, Hong Kong, or mainland. '
        'Only words of two characters or more are changed. '
        'A name can still change, such as “三藩市” to “舊金山”.',
        '补上台湾、香港或大陆在维基百科里的地区用词。'
        '只改两个字及以上的词。'
        '少数地名、人名仍会变，例如「三藩市」变成「舊金山」。',
        '補上台灣、香港或大陸在維基百科裡的地區用詞。'
        '只改兩個字及以上的詞。'
        '少數地名、人名仍會變，例如「三藩市」變成「舊金山」。'),
    'skipped; OpenCC keeps the characters': _T(
        'skipped; OpenCC keeps the characters',
        '已跳过；单字仍由 OpenCC 决定',
        '已跳過；單字仍由 OpenCC 決定'),
    'Apply MediaWiki post-processing after OpenCC (Default: False)': _T(
        'Apply MediaWiki post-processing after OpenCC (Default: off)',
        'OpenCC 后再做 MediaWiki 后处理（默认：关）',
        'OpenCC 後再做 MediaWiki 後處理（預設：關）'),
    'MediaWiki zhconv layer: {0}': _T(
        'MediaWiki zhconv layer: {0}',
        'MediaWiki zhconv 层：{0}',
        'MediaWiki zhconv 層：{0}'),
    'MediaWiki zhconv layer unavailable; skipping': _T(
        'MediaWiki zhconv layer unavailable; skipping',
        'MediaWiki zhconv 不可用，已跳过',
        'MediaWiki zhconv 不可用，已跳過'),
    'MediaWiki zhconv: on': _T(
        'MediaWiki post-processing: on',
        'MediaWiki后处理：开',
        'MediaWiki後處理：開'),
    'MediaWiki zhconv: off': _T(
        'MediaWiki post-processing: off',
        'MediaWiki后处理：关',
        'MediaWiki後處理：關'),
    'Quotation Marks': _T('Set language symbols', '设置语言符号', '設定語言符號'),
    'Advanced options': _T('Advanced options', '高级选项', '進階選項'),
    'Output and fonts': _T('Output and fonts', '输出与字体', '輸出與字體'),
    'Bilingual annotation section': _T(
        'Bilingual annotation',
        '双语批注',
        '雙語批註'),
    'Image text': _T('Image text', '图片文字', '圖片文字'),
    'Example': _T('Example', '示例', '範例'),
    'Click example to switch option': _T(
        'Click the example to switch options',
        '点击示例可切换选项',
        '點擊範例可切換選項'),
    'Click example to toggle option': _T(
        'Click the example to toggle this option',
        '点击示例可开关此选项',
        '點擊範例可開關此選項'),
    'Text Direction:': _T('Set text direction:', '设置文字方向：', '設定文字方向：'),
    'Horizontal': _T('Left to right (horizontal)', '从左到右（横排）', '從左到右（橫排）'),
    'Vertical': _T('Top to bottom (vertical)', '从上到下（竖排）', '從上到下（直排）'),
    'Horizontal (short)': _T('Horizontal', '横排', '橫排'),
    'Vertical (short)': _T('Vertical', '竖排', '直排'),
    'Keep original layout': _T(
        'Keep the original layout as-is',
        '保持原文排版，不改变横排或竖排',
        '保持原文排版，不改變橫排或直排'),
    'Select the desired text orientation': _T(
        'Choose left-to-right or top-to-bottom reading order',
        '选择从左到右或从上到下的阅读顺序',
        '選擇從左到右或從上到下的閱讀順序'),
    'Update punctuation': _T('Update punctuation', '更新标点', '更新標點'),
    'Quotation marks help': _T(
        'Switch quotation marks to match the target Chinese form.',
        '按目标文种切换引号样式。',
        '依目標文種切換引號樣式。'),
    # Script-demo phrases (glyphs differ); pick by source script, not UI language.
    'Quote example text simp': _T(
        '万里长城',
        '万里长城',
        '万里长城'),
    'Quote example text trad': _T(
        '萬里長城',
        '萬里長城',
        '萬里長城'),
    'Quote example no change': _T(
        '“万里长城”',
        '“万里长城”',
        '「萬里長城」'),
    'Quote example to trad': _T(
        '“万里长城” → 「萬里長城」',
        '“万里长城” → 「萬里長城」',
        '“万里长城” → 「萬里長城」'),
    'Quote example to simp': _T(
        '「萬里長城」 → “万里长城”',
        '「萬里長城」 → “万里长城”',
        '「萬里長城」 → “万里长城”'),
    'Include metadata': _T(
        'Include metadata',
        '包含 Metadata 信息',
        '包含 Metadata 資訊'),
    'Include metadata help': _T(
        'Also convert title, authors, tags, publisher, and Comments.',
        '同时转换书名、作者、标签、出版商和简介。',
        '同時轉換書名、作者、標籤、出版商和簡介。'),
    'CJK font policy': _T(
        'Chinese font strategy',
        '中文字体策略',
        '中文字體策略'),
    'CJK font policy keep': _T(
        'Keep as-is',
        '保持原样',
        '保持原樣'),
    'CJK font policy serif': _T(
        'Unify as Song/Serif style',
        '统一为宋体风格 (Serif)',
        '統一為宋體風格 (Serif)'),
    'CJK font policy sans': _T(
        'Unify as Hei/Sans style',
        '统一为黑体风格 (Sans)',
        '統一為黑體風格 (Sans)'),
    'Current fonts: {0}': _T(
        'Current fonts: {0}',
        '当前的字体为「{0}」',
        '目前的字體為「{0}」'),
    'No specific fonts detected; the reader’s default fonts will be used.': _T(
        'No specific fonts detected; the reader’s default fonts will be used.',
        '当前无特定字体，会使用系统默认字体',
        '目前無特定字體，會使用系統預設字體'),
    'CJK font policy serif help': _T(
        'Unify body text to Song/Ming (serif) style fonts.',
        '将正文统一为宋体/明体风格。',
        '將正文統一為宋體/明體風格。'),
    'CJK font policy sans help': _T(
        'Unify body text to Hei/Gothic (sans-serif) style fonts.',
        '将正文统一为黑体/哥特风格。',
        '將正文統一為黑體/哥德風格。'),
    'CJK embedded simplified font warning': _T(
        'This book embeds “{0}”, which may lack Traditional glyphs. Prefer a unify option.',
        '本书内嵌了「{0}」，可能缺少繁体字形。建议改选统一字体风格。',
        '本書內嵌了「{0}」，可能缺少繁體字形。建議改選統一字體風格。'),
    'CJK embedded font general warning': _T(
        'This book has embedded fonts; keep-as-is may look inconsistent after conversion.',
        '本书含内嵌字体；保持原样时，转换后外观可能不一致。',
        '本書含內嵌字體；保持原樣時，轉換後外觀可能不一致。'),
    'Add identifying suffix to generated book title': _T(
        'Add identifying suffix to generated book title',
        '为新书标题增加识别后缀',
        '為新書標題增加識別後綴'),
    'Suffix timestamp format': _T(
        'Suffix timestamp format',
        '后缀时间戳格式',
        '後綴時間戳格式'),
    'Suffix timestamp off': _T(
        'Off',
        '不开启',
        '不開啟'),
    'Suffix timestamp iso': _T(
        'ISO-like (sortable)',
        'ISO 风格（便于排序）',
        'ISO 風格（便於排序）'),
    'Suffix timestamp compact': _T(
        'Compact',
        '紧凑式',
        '緊湊式'),
    'Suffix timestamp no seconds': _T(
        'No seconds',
        '不含秒',
        '不含秒'),
    'Generated book suffix help': _T(
        'Append a short marker (form, region, optional timestamp) to the new book title. '
        'Choose Off to skip the identifying suffix.',
        '在新书标题末尾加上识别标记（文种、地区、可选时间戳）。选「不开启」则不加识别后缀。',
        '在新書標題末尾加上識別標記（文種、地區、可選時間戳）。選「不開啟」則不加識別後綴。'),
    'Use conversion date for new book': _T(
        'Set Date of new book to conversion time',
        '新书「日期」使用转换时间',
        '新書「日期」使用轉換時間'),
    'Use conversion date for new book help': _T(
        'New book Date is today so you can find it by sorting Date. '
        'Off: keep the source book Date.',
        '新书的「日期」为转换当天，便于按日期排序查找。关闭：沿用源书的日期。',
        '新書的「日期」為轉換當天，便於按日期排序查找。關閉：沿用源書的日期。'),
    # Target markers in title-suffix examples (mirror library_flow kinds).
    'Suffix target simplified': _T('简体中文', '简体中文', '簡體中文'),
    'Suffix target traditional': _T('繁体中文', '繁体中文', '繁體中文'),
    'Suffix target traditional hong kong': _T(
        '繁體中文_香港', '繁體中文_香港', '繁體中文_香港'),
    'Suffix target traditional taiwan': _T(
        '繁體中文_台灣', '繁體中文_台灣', '繁體中文_台灣'),
    'Suffix target japanese kanji': _T('日文汉字', '日文汉字', '日文漢字'),
    'Suffix target chinese conversion': _T('中文转换', '中文转换', '中文轉換'),
    # {} = localized Suffix target… (current output language).
    'Generated book suffix example': _T(
        'BookTitle_{}_07-29_21-34',
        '书名_{}_07-29_21-34',
        '書名_{}_07-29_21-34'),
    'Generated book suffix example off': _T(
        'BookTitle',
        '书名',
        '書名'),
    'Generated book suffix example iso': _T(
        'BookTitle_{}_2026-08-06_14-23-09',
        '书名_{}_2026-08-06_14-23-09',
        '書名_{}_2026-08-06_14-23-09'),
    'Generated book suffix example compact': _T(
        'BookTitle_{}_20260806_142309',
        '书名_{}_20260806_142309',
        '書名_{}_20260806_142309'),
    'Generated book suffix example no seconds': _T(
        'BookTitle_{}_2026-08-06_14-23',
        '书名_{}_2026-08-06_14-23',
        '書名_{}_2026-08-06_14-23'),
    'Store conversion info in Comments': _T(
        'Store conversion info in Comments',
        '将转换信息写入简介',
        '將轉換資訊寫入簡介'),
    'Store conversion info in Comments help': _T(
        'Append a short conversion summary to Comments for the new book.',
        '在简介里追加本次转换摘要。',
        '在簡介裡追加本次轉換摘要。'),
    'Comments script tags: {}': _T(
        'Script: {}',
        '脚本：{}',
        '腳本：{}'),
    'Comments image count: {}': _T(
        'Images: {}',
        '图片数：{}',
        '圖片數：{}'),
    'Comments embedded fonts: {}': _T(
        'Embedded fonts: {}',
        '嵌入字体：{}',
        '嵌入字體：{}'),
    'Comments embedded fonts none': _T(
        'none',
        '无',
        '無'),
    'Comments ebook version: {}': _T(
        'Format version: {}',
        '电子书版本：{}',
        '電子書版本：{}'),
    'Create Chinese script column': _T(
        'Add Simpl/Trad mark',
        '增加简繁标记',
        '增加簡繁標記'),
    'Chinese script column title': _T(
        'Simpl/Trad marks',
        '简繁标记',
        '簡繁標記'),
    'Chinese script column purpose': _T(
        'Adds a custom column of Simpl/Trad marks, like book tags, separated by commas. '
        'It shows up after you restart calibre. A Simplified Chinese book gets the mark 「简体中文」.',
        '增加简繁标记自定义列，类似书籍标签，逗号分割，重启后生效。'
        '如简体中文书籍会增加「简体中文」的标记。',
        '增加簡繁標記自訂欄，類似書籍標籤，逗號分割，重啟後生效。'
        '如簡體中文書籍會增加「简体中文」的標記。'),
    'Chinese script column name': _T(
        'Simpl/Trad',
        '简繁标记',
        '簡繁標記'),
    'Chinese script column description': _T(
        'Comma-separated Simpl/Trad marks, like tags. A Simplified book is marked 简体中文.',
        '类似书籍标签，逗号分隔。简体中文书籍会标上「简体中文」。',
        '類似書籍標籤，逗號分隔。簡體中文書籍會標上「简体中文」。'),
    'Chinese script mark no selection': _T(
        'Select one book, then add the Simpl/Trad mark.',
        '请先选中一本书，再增加简繁标记。',
        '請先選取一本書，再增加簡繁標記。'),
    'Chinese script mark not one book': _T(
        'Add the mark to one book at a time. {count} books are selected: {titles}.',
        '增加简繁标记一次只能处理一本书。当前选中了 {count} 本：{titles}。',
        '增加簡繁標記一次只能處理一本書。目前選取了 {count} 本：{titles}。'),
    'Chinese script mark already': _T(
        '“{title}” already has the Simpl/Trad mark: {marks}.',
        '《{title}》已经有简繁标记：{marks}。',
        '《{title}》已經有簡繁標記：{marks}。'),
    'Chinese script mark added': _T(
        'Added Simpl/Trad marks to “{title}”: {marks}.',
        '已为《{title}》增加简繁标记：{marks}。',
        '已為《{title}》增加簡繁標記：{marks}。'),
    'Chinese script mark added restart': _T(
        'Added Simpl/Trad marks to “{title}”: {marks}. Restart calibre to show this column in the library.',
        '已为《{title}》增加简繁标记：{marks}。重启 calibre 后，这一列会显示在书库中。',
        '已為《{title}》增加簡繁標記：{marks}。重啟 calibre 後，這一欄會顯示在書庫中。'),
    'Chinese script mark unknown script': _T(
        'Could not tell whether “{title}” is Simplified or Traditional, so no mark was added.',
        '无法判断《{title}》是简体还是繁体，未增加标记。',
        '無法判斷《{title}》是簡體還是繁體，未增加標記。'),
    'Chinese script mark no format': _T(
        '“{title}” has no EPUB or AZW3, so no Simpl/Trad mark was added.',
        '《{title}》没有 EPUB 或 AZW3，无法增加简繁标记。',
        '《{title}》沒有 EPUB 或 AZW3，無法增加簡繁標記。'),
    'Chinese script mark failed': _T(
        'Could not add Simpl/Trad marks to “{title}” ({marks}): {error}',
        '无法为《{title}》增加简繁标记（{marks}）：{error}',
        '無法為《{title}》增加簡繁標記（{marks}）：{error}'),
    'Chinese script mark not saved': _T(
        'the mark was not saved',
        '标记没有写入',
        '標記沒有寫入'),
    'Chinese script column exists': _T(
        'This library already has the Script column.',
        '当前书库已有书写系统列。',
        '目前書庫已有書寫系統欄。'),
    'Chinese script column created': _T(
        'Created the Script column. Restart calibre, then convert again '
        'so new books receive the tags.',
        '已创建书写系统列。请重启 calibre，然后再转换，新书才会写入标记。',
        '已建立書寫系統欄。請重啟 calibre，然後再轉換，新書才會寫入標記。'),
    'Chinese script column renamed': _T(
        'Updated the column heading to “{}”. Restart calibre if the book list still shows the old name.',
        '已将栏名更新为「{}」。若书单仍显示旧名称，请重启 calibre。',
        '已將欄名更新為「{}」。若書單仍顯示舊名稱，請重啟 calibre。'),
    'Chinese script column create failed: {}': _T(
        'Could not create the Script column: {}',
        '无法创建书写系统列：{}',
        '無法建立書寫系統欄：{}'),
    'Chinese script column missing': _T(
        'No Simpl/Trad column in this library. Add the mark in the conversion '
        'dialog, then restart calibre.',
        '当前书库没有简繁标记列。请在转换对话框中增加简繁标记，然后重启 calibre。',
        '目前書庫沒有簡繁標記欄。請在轉換對話框中增加簡繁標記，然後重啟 calibre。'),
    'Chinese script column no library': _T(
        'Open a calibre library first.',
        '请先打开一个 calibre 书库。',
        '請先開啟一個 calibre 書庫。'),
    'Bilingual annotation': _T(
        'Bilingual annotation (show original below)',
        '双语批注（原文显示在下方）',
        '雙語批註（原文顯示在下方）'),
    'Bilingual annotation help': _T(
        'Show converted text on the main line, with the original below in smaller type.',
        '主行显示转换结果，下方以小字显示原文。',
        '主行顯示轉換結果，下方以小字顯示原文。'),
    'Bilingual original mode': _T(
        'Bilingual original mode',
        '双语原文模式',
        '雙語原文模式'),
    'Bilingual mode keep full original': _T(
        'Keep full original',
        '保留原文',
        '保留原文'),
    'Bilingual mode keep changed characters': _T(
        'Keep changed characters only',
        '保留原文字',
        '保留原文字'),
    'Bilingual mode full help': _T(
        'Second line shows the complete original (continuous).',
        '第二行展示完整原文（连续）。',
        '第二行展示完整原文（連續）。'),
    'Bilingual mode changed help': _T(
        'Second line keeps only changed characters (gapped).',
        '第二行仅保留发生转换的原文字（间断）。',
        '第二行僅保留發生轉換的原文字（間斷）。'),
    'Bilingual example primary': _T(
        '軟件公司發佈了新程式',
        '軟件公司發佈了新程式',
        '軟件公司發佈了新程式'),
    'Bilingual example full secondary': _T(
        '软件公司发布了新程序',
        '软件公司发布了新程序',
        '软件公司发布了新程序'),
    'Bilingual example changed secondary': _T(
        '軟　　發佈　　程式',
        '軟　　發佈　　程式',
        '軟　　發佈　　程式'),
    'Bilingual original mode: {0}': _T(
        'Bilingual original mode: {0}',
        '双语原文模式：{0}',
        '雙語原文模式：{0}'),
    'Bilingual original mode: full or changed (Default: full)': _T(
        'Bilingual original mode: full or changed (Default: full)',
        '双语原文模式：full（保留原文）或 changed（保留原文字），默认 full',
        '雙語原文模式：full（保留原文）或 changed（保留原文字），預設 full'),
    'Forced conversion (coverage first)': _T(
        'Forced conversion (coverage first)',
        '强制转换（覆盖优先）',
        '強制轉換（覆蓋優先）'),
    'Forced conversion coverage help': _T(
        'Convert mixed Simplified/Traditional text more aggressively. Requires bilingual annotation. '
        'Example: 软體/软件 → 軟件',
        '混合简繁时尽量多转（需开启双语）。例如：软體/软件 → 軟件',
        '混合簡繁時盡量多轉（需開啟雙語）。例如：軟體/軟件 → 軟件'),
    'Forced pivot conversion: {0}': _T(
        'Forced pivot conversion: {0}',
        '简体枢轴强制转换：{0}',
        '簡體樞軸強制轉換：{0}'),
    'enabled': _T('enabled', '已开启', '已開啟'),
    'disabled': _T('disabled', '已关闭', '已關閉'),
    'Force coverage-first conversion through a Simplified pivot (requires --bilingual-annotation)': _T(
        'Force coverage-first conversion through a Simplified pivot (requires --bilingual-annotation)',
        '通过简体枢轴强制进行覆盖优先转换（需要 --bilingual-annotation）',
        '透過簡體樞軸強制進行覆蓋優先轉換（需要 --bilingual-annotation）'),
    '--force-pivot requires --direction s2t and --bilingual-annotation': _T(
        '--force-pivot requires --direction s2t and --bilingual-annotation',
        '--force-pivot 需要同时使用 --direction s2t 和 --bilingual-annotation',
        '--force-pivot 需要同時使用 --direction s2t 和 --bilingual-annotation'),
    'Lighter output': _T(
        'Lighter output',
        '轻量输出',
        '輕量輸出'),
    'Remove embedded font files': _T(
        'Remove embedded font files',
        '移除嵌入字体文件',
        '移除嵌入字體檔案'),
    'Remove embedded font files help': _T(
        'Drop fonts packed in the book for a smaller, faster file; readers use system fonts.',
        '去掉书内字体，体积更小、处理更快；阅读器用系统字体。',
        '去掉書內字體，體積更小、處理更快；閱讀器用系統字體。'),
    'Remove image files from book': _T(
        'Remove image files from the book',
        '移除书中的图片文件',
        '移除書中的圖片檔案'),
    'Remove image files from book help': _T(
        'Drop illustrations and the cover for a near text-only book that processes faster.',
        '去掉插图与封面等图片，留下偏纯文本；处理更快。',
        '去掉插圖與封面等圖片，留下偏純文字；處理更快。'),
    'Remove leading spaces': _T(
        'Remove leading spaces',
        '移除开头空格',
        '移除開頭空格'),
    'Remove leading spaces help': _T(
        'Drop spaces at the start of a paragraph, including the two Chinese spaces often used as an indent.',
        '去掉段落开头的空格，包括常用来缩进的两个中文空格。',
        '去掉段落開頭的空格，包括常用來縮排的兩個中文空格。'),
    'Add paragraph gap': _T(
        'Add a small gap between paragraphs',
        '为段落之间增加小间距',
        '為段落之間增加小間距'),
    'Add paragraph gap help': _T(
        'After the opening spaces are removed, paragraphs can sit too close together. '
        'When this is on, the current spacing is checked. If the space above or below a paragraph '
        'is already greater than 0, it is left unchanged, so converting again does not stack another gap. '
        'Only when there is no gap does it add a common small bottom margin of 0.8em.',
        '移除段落开头空格后，如果段落之间间距过小，排版会很差。勾选后会检查当前的段落间距：'
        '上下外边距已经大于 0 就不再改，避免多次转换把间距越加越大；'
        '只有没有间距时，才加上常见的 0.8em 下边距，保证基本的可读性。',
        '移除段落開頭空格後，如果段落之間間距過小，排版會很差。勾選後會檢查目前的段落間距：'
        '上下外邊距已經大於 0 就不再改，避免多次轉換把間距越加越大；'
        '只有沒有間距時，才加上常見的 0.8em 下邊距，保證基本的可讀性。'),
    'Vision OCR disabled because images removed': _T(
        'OCR needs images, so it is unavailable while “Remove image files” is on.',
        'OCR 需要图片；已勾选「移除书中的图片文件」时不可用。',
        'OCR 需要圖片；已勾選「移除書中的圖片檔案」時不可用。'),
    'Progress stage lighter output': _T(
        'Removing fonts/images…',
        '正在移除字体/图片…',
        '正在移除字體/圖片…'),
    'Enable Vision OCR image enhancement': _T(
        'Enable Vision OCR image enhancement',
        '启用 Vision OCR 的图片增强功能',
        '啟用 Vision OCR 的圖片增強功能'),
    'Vision OCR help': _T(
        'Recognize Chinese text in images and include it in conversion (supported systems only).',
        '识别图片中的中文并参与转换（仅支持的系统可用）。',
        '辨識圖片中的中文並參與轉換（僅支援的系統可用）。'),
    'Vision OCR unsupported': _T(
        'Image text recognition unavailable',
        '图片识字暂不可用',
        '圖片識字暫不可用'),
    'Vision OCR unsupported message': _T(
        'Reading Chinese in pictures needs macOS 12 or later. It was turned off for this conversion.',
        '识别图片中的中文需要 macOS 12 或更高版本。本次转换已关闭这项功能。',
        '辨識圖片中的中文需要 macOS 12 或更高版本。本次轉換已關閉這項功能。'),
    'Vision OCR language notice': _T(
        'Vision OCR Language Notice',
        'Vision OCR 语言支持提醒',
        'Vision OCR 語言支援提醒'),
    'Vision OCR language notice summary': _T(
        'The preferred OCR language is not currently available on this macOS device.',
        '当前设备缺少本次 OCR 识别所需的优先语言支持。',
        '目前裝置缺少本次 OCR 辨識所需的優先語言支援。'),
    'OCR language missing problem': _T(
        'Preferred OCR language ({}) is missing on this system.',
        '由于识别语言（{}）缺失，OCR 识别结果可能不稳定。',
        '由於辨識語言（{}）缺失，OCR 辨識結果可能不穩定。'),
    'OCR language missing suggestion': _T(
        'It is recommended to disable Vision OCR enhancement for this conversion.',
        '建议本次不要勾选 OCR 识别增强功能。',
        '建議本次不要勾選 OCR 辨識增強功能。'),
    'OCR language missing action': _T(
        'Open macOS Settings > General > Language & Region, add/download the required language pack, then retry OCR.',
        '前往 macOS「系统设置 > 通用 > 语言与地区」，添加并下载对应语言支持后再开启 OCR。',
        '前往 macOS「系統設定 > 一般 > 語言與地區」，新增並下載對應語言支援後再啟用 OCR。'),
    'Vision OCR large job notice': _T(
        'Large Vision OCR Job',
        '大量图片 OCR 提醒',
        '大量圖片 OCR 提醒'),
    'Vision OCR large job summary': _T(
        'Detected {} image(s). OCR may take a long time. Do you want to run OCR for this conversion?',
        '检测到 {} 张图片。OCR 可能耗时较长，是否对本次转换执行 OCR？',
        '偵測到 {} 張圖片。OCR 可能耗時較長，是否對本次轉換執行 OCR？'),
    'Vision OCR large job details': _T(
        'Choosing “Skip OCR” keeps the other conversion settings and disables OCR for this run only.',
        '选择“跳过 OCR”会保留其他转换设置，并且仅本次运行禁用 OCR。',
        '選擇「略過 OCR」會保留其他轉換設定，且僅本次執行停用 OCR。'),
    'Run OCR': _T('Run OCR', '执行 OCR', '執行 OCR'),
    'Skip OCR': _T('Skip OCR', '跳过 OCR', '略過 OCR'),
    'OCR notice problem line': _T(
        'Problem: {}',
        '问题：{}',
        '問題：{}'),
    'OCR notice suggestion line': _T(
        'Suggestion: {}',
        '建议：{}',
        '建議：{}'),
    'OCR notice action line': _T(
        'Action: {}',
        'Action：{}',
        'Action：{}'),
    'OCR disabled preview': _T(
        'OCR is disabled; no recognition preview is available.',
        'OCR 没有开启，暂无识别结果预览',
        'OCR 未啟用，暫無辨識結果預覽'),
    'OCR enabled but no preview': _T(
        'Vision OCR ran but no image text sample was captured.',
        'Vision OCR 已开启，但暂无可展示的识别样本。',
        'Vision OCR 已啟用，但暫無可顯示的辨識樣本。'),
    'OCR preview header': _T(
        'Recent OCR samples (latest 3):',
        '最近 3 条图片 OCR 结果：',
        '最近 3 筆圖片 OCR 結果：'),
    'OCR preview item': _T(
        '[{}] Image: {}',
        '[{}] 图片：{}',
        '[{}] 圖片：{}'),
    'OCR preview recognized': _T(
        'Recognized: {}',
        '识别结果：{}',
        '辨識結果：{}'),
    'OCR preview converted': _T(
        'Converted: {}',
        '转换结果：{}',
        '轉換結果：{}'),
    'No OCR sample text': _T(
        'No sample text',
        '无示例文本',
        '無示例文字'),
    'OCR summary line': _T(
        'OCR triggered: recognized {} image(s), generated {} text result(s). Samples: {}',
        'OCR 已触发：识别了 {} 张图片，汇总了 {} 个文字结果。示例：{}',
        'OCR 已觸發：辨識了 {} 張圖片，彙整了 {} 個文字結果。示例：{}'),
    'OCR summary images line': _T(
        'Image count: {}, names (up to 3): {}',
        '图片数量：{}，名称（最多 3 个）：{}',
        '圖片數量：{}，名稱（最多 3 個）：{}'),
    'OCR enabled but not used summary': _T(
        'OCR is enabled but was not used in this conversion (no eligible image text found).',
        'OCR 已开启，但本次未触发（未找到可处理的图片文字）。',
        'OCR 已啟用，但本次未觸發（未找到可處理的圖片文字）。'),
    'OCR enabled but no image resources summary': _T(
        'OCR is enabled but this EPUB package contains no image resources.',
        'OCR 已开启，但该 EPUB 包内未检测到图片资源。',
        'OCR 已啟用，但該 EPUB 套件內未偵測到圖片資源。'),
    'OCR enabled but no delta summary': _T(
        'OCR ran, but recognized text matches existing image descriptions so no file changes were needed.',
        'OCR 已执行，但识别结果与现有图片说明一致，因此未产生文件变更。',
        'OCR 已執行，但辨識結果與現有圖片說明一致，因此未產生檔案變更。'),
    'OCR executed with no content delta; creating a new copy for review.': _T(
        'OCR executed with no content delta; creating a new copy for review.',
        'OCR 已执行且内容无差异；仍将创建一本新副本供你复核。',
        'OCR 已執行且內容無差異；仍會建立一本新副本供你複核。'),
    'Settings...': _T('Settings...', '设置…', '設定…'),
    'Entire eBook': _T('Entire eBook', '整本电子书', '整本電子書'),
    'Current File': _T('Current File', '当前文件', '目前檔案'),
    'Tagged Text in Current File': _T('Tagged Text in Current File', '当前文件中的标记文本', '目前檔案中的標記文字'),
    '“Tagged Text” is bracketed by <!--PI_SELTEXT_START--> and <!--PI_SELTEXT_END-->': _T(
        '“Tagged Text” is bracketed by <!--PI_SELTEXT_START--> and <!--PI_SELTEXT_END-->',
        '“标记文本”由 <!--PI_SELTEXT_START--> 与 <!--PI_SELTEXT_END--> 括起',
        '「標記文字」由 <!--PI_SELTEXT_START--> 與 <!--PI_SELTEXT_END--> 括起'),
    'Source': _T('Set conversion source', '设置转换范围', '設定轉換範圍'),
    'Punctuation': _T('Punctuation', '标点', '標點'),
    'Clear All': _T('Clear All', '全部清除', '全部清除'),
    'Set All': _T('Set All', '全部选中', '全部選取'),
    'Default': _T('Default', '默认', '預設'),
    'Valid input/output combinations:\nNot Applicable': _T(
        'Valid input/output combinations:\nNot Applicable',
        '有效的输入/输出组合：\n不适用', '有效的輸入/輸出組合：\n不適用'),
    'Valid input/output combinations:\nHong Kong/Mainland\nMainland/Mainland\nTaiwan/Mainland\nMainland/Japanese Kanji': _T(
        'Valid input/output combinations:\nHong Kong/Mainland\nMainland/Mainland\nTaiwan/Mainland\nMainland/Japanese Kanji',
        '有效的输入/输出组合：\n香港/大陆\n大陆/大陆\n台湾/大陆\n大陆/日本汉字',
        '有效的輸入/輸出組合：\n香港/大陸\n大陸/大陸\n臺灣/大陸\n大陸/日本漢字'),
    'Valid input/output combinations:\nMainland/Hong Kong\nMainland/Mainland\nMainland/Taiwan\nJapanese Kanji/Mainland': _T(
        'Valid input/output combinations:\nMainland/Hong Kong\nMainland/Mainland\nMainland/Taiwan\nJapanese Kanji/Mainland',
        '有效的输入/输出组合：\n大陆/香港\n大陆/大陆\n大陆/台湾\n日本汉字/大陆',
        '有效的輸入/輸出組合：\n大陸/香港\n大陸/大陸\n大陸/臺灣\n日本漢字/大陸'),
    'Valid input/output combinations:\nHong Kong/Mainland\nMainland/Hong Kong\nTaiwan/Mainland\nMainland/Taiwan\nMainland/Mainland\nHong Kong/Hong Kong\nTaiwan/Taiwan\nHong Kong/Taiwan\nTaiwan/Hong Kong': _T(
        'Valid input/output combinations:\nHong Kong/Mainland\nMainland/Hong Kong\nTaiwan/Mainland\nMainland/Taiwan\nMainland/Mainland\nHong Kong/Hong Kong\nTaiwan/Taiwan\nHong Kong/Taiwan\nTaiwan/Hong Kong',
        '有效的输入/输出组合：\n香港/大陆\n大陆/香港\n台湾/大陆\n大陆/台湾\n大陆/大陆\n香港/香港\n台湾/台湾\n香港/台湾\n台湾/香港',
        '有效的輸入/輸出組合：\n香港/大陸\n大陸/香港\n臺灣/大陸\n大陸/臺灣\n大陸/大陸\n香港/香港\n臺灣/臺灣\n香港/臺灣\n臺灣/香港'),
    'Target phrases not available for Hong Kong ↔ Taiwan conversion. Only character variants are adjusted; regional wording is not swapped.': _T(
        'Target phrases not available for Hong Kong ↔ Taiwan conversion. Only character variants are adjusted; regional wording is not swapped.',
        '香港与台湾互转时不适用惯用词语选项。仅调整字形/变体，不进行两岸用词替换。',
        '香港與臺灣互轉時不適用慣用詞語選項。僅調整字形/變體，不進行兩岸用詞替換。'),
    'Convert Chinese Text Simplified/Traditional': _T(
        'Convert Chinese Simplified/Traditional', '简繁中文转换', '簡繁中文轉換'),
    'No book open': _T('No book open', '未打开书籍', '未開啟書籍'),
    'Need to have a book open first.': _T(
        'Open a book first, then convert.', '请先打开一本书，再进行转换。', '請先開啟一本書，再進行轉換。'),
    'Before: Text Conversion': _T('Before: Text Conversion', '之前：文字转换', '之前：文字轉換'),
    'No Changes': _T('No Changes', '无更改', '無變更'),
    'The output configuration selected is not supported.\n Please use a different Input/Output Language Styles combination': _T(
        'This language combination cannot be converted. Please choose another conversion direction.',
        '当前的语言组合无法转换，请另选一种转换方向。',
        '目前的語言組合無法轉換，請另選一種轉換方向。'),
    'Failed': _T('Failed', '失败', '失敗'),
    'Failed to convert Chinese, click "Show details" for more info': _T(
        'Failed to convert Chinese, click "Show details" for more info',
        '中文转换失败，点击“显示详情”了解更多信息',
        '中文轉換失敗，點擊「顯示詳情」了解更多資訊'),
    'No text meeting your criteria was found to change.\nNo changes made.': _T(
        'Nothing needed to be changed.',
        '没有需要更改的内容。',
        '沒有需要變更的內容。'),
    'Cannot Process': _T('Cannot Process', '无法处理', '無法處理'),
    'No file open for editing or the current file is not an (x)html file.': _T(
        'Open an HTML file in the editor, then convert.',
        '请先在编辑器中打开一个 HTML 文件，再进行转换。',
        '請先在編輯器中開啟一個 HTML 檔案，再進行轉換。'),
    'Converting': _T('Converting', '正在转换', '正在轉換'),
    'OK': _T('OK', '确定', '確定'),
    'Start Processing': _T('Start Processing', '开始处理', '開始處理'),
    'Cancel': _T('Cancel', '取消', '取消'),
    'Processing…': _T('Processing…', '处理中…', '處理中…'),
    'Processing complete': _T('Processing complete', '处理完成', '處理完成'),
    'OCR progress': _T('OCR Progress', 'OCR 进度', 'OCR 進度'),
    'Processing progress': _T('Processing Progress', '处理进度', '處理進度'),
    'OCR progress status': _T(
        'OCR progress: {}/{} image(s)',
        'OCR 进度：已处理 {}/{} 张图片',
        'OCR 進度：已處理 {}/{} 張圖片'),
    'Progress stage starting': _T(
        'Starting…',
        '开始…',
        '開始…'),
    'Progress stage metadata': _T(
        'Updating metadata…',
        '正在更新元数据…',
        '正在更新中繼資料…'),
    'Progress stage orientation': _T(
        'Updating text direction…',
        '正在更新文字方向…',
        '正在更新文字方向…'),
    'Progress stage html': _T(
        'Converting text {}/{}',
        '正在转换正文 {}/{}',
        '正在轉換正文 {}/{}'),
    'Progress stage polish': _T(
        'Updating styles…',
        '正在更新样式…',
        '正在更新樣式…'),
    'Progress stage complete': _T(
        'Book conversion step complete',
        '本书转换步骤完成',
        '本書轉換步驟完成'),
    'OCR completed status': _T(
        '{} image(s) OCR completed',
        '{} 张图片 OCR 已经处理完成',
        '{} 張圖片 OCR 已經處理完成'),
    'Result preview': _T('Result preview', '处理结果预览', '處理結果預覽'),
    'New books will be added to the library; original files are not modified.': _T(
        'New books will be added to the library; original files are not modified.',
        '将在书库中新建书籍，不会修改原书文件。',
        '將在書庫中新建書籍，不會修改原書檔案。'),
    'Processing ({}/{}): {}': _T(
        'Processing ({}/{}): {}', '正在处理（{}/{}）：{}', '正在處理（{}/{}）：{}'),
    'Current book progress label': _T(
        '{}/{} “{}”',
        '{}/{}《{}》',
        '{}/{}《{}》'),
    'Preparing background conversion…': _T(
        'Preparing background conversion…',
        '正在准备后台转换…',
        '正在準備背景轉換…'),
    'Background conversion is still running. You can reopen this window when processing completes.': _T(
        'Background conversion is still running. You can reopen this window when processing completes.',
        '后台转换仍在进行。处理完成后会重新显示此窗口。',
        '背景轉換仍在進行。處理完成後會重新顯示此視窗。'),
    'Hide': _T('Hide', '隐藏', '隱藏'),
    'Library conversion is already running.': _T(
        'A library conversion is already running. Please wait until it finishes.',
        '书库转换正在进行，请等这次完成后再试。',
        '書庫轉換正在進行，請等這次完成後再試。'),
    'No changes for “{}”; no new book created.': _T(
        'No changes for “{}”; no new book created.',
        '《{}》无可用更改，未创建新书。',
        '《{}》無可用變更，未建立新書。'),
    '—— {} ——': _T('—— {} ——', '—— {} ——', '—— {} ——'),
    'Source: {}\nNew book: {}\nLibrary id: {}\nFormat: {}\nSuffix: {}': _T(
        'Source: {}\nNew book: {}\nLibrary id: {}\nFormat: {}\nSuffix: {}',
        '原书：{}\n新书：{}\n书库编号：{}\n格式：{}\n后缀：{}',
        '原書：{}\n新書：{}\n書庫編號：{}\n格式：{}\n後綴：{}'),
    'Source: {}\nNew book: {}\nLibrary id: {}\nFormat: {}': _T(
        'Source: {}\nNew book: {}\nLibrary id: {}\nFormat: {}',
        '原书：{}\n新书：{}\n书库编号：{}\n格式：{}',
        '原書：{}\n新書：{}\n書庫編號：{}\n格式：{}'),
    'Saved file log line': _T(
        'Saved file: {}, save path: {}',
        '已保存文件：{}，保存路径：{}',
        '已儲存檔案：{}，儲存路徑：{}'),
    'Saved file name: {}': _T(
        'Saved file: {}',
        '已保存文件：{}',
        '已儲存檔案：{}'),
    'Saved file path: {}': _T(
        'Save path: {}',
        '保存路径：{}',
        '儲存路徑：{}'),
    'Log conversion id: {}': _T(
        'Conversion id: {}',
        '转换标识：{}',
        '轉換識別：{}'),
    'Log generated at (local time): {}': _T(
        'Generated at (local time): {}',
        '生成时间（本地时间）：{}',
        '產生時間（本地時間）：{}'),
    'Log suffix time hint': _T(
        'The suffix ends with hour-minute-second (HH-MM-SS); it is not the plugin version.',
        '后缀末尾为时-分-秒（HH-MM-SS），用于区分同次转换的新书，并非插件版本号。',
        '後綴末尾為時-分-秒（HH-MM-SS），用於區分同次轉換的新書，並非外掛版本號。'),
    'Converted by Chinese Conversion · 简繁转换(for calibre) plugin': _T(
        'Converted by the “Chinese Conversion · 简繁转换(for calibre)” plugin',
        '由「Chinese Conversion · 简繁转换(for calibre)」插件转换',
        '由「Chinese Conversion · 簡繁轉換(for calibre)」外掛轉換'),
    'Plugin comments tagline': _T(
        'Supports horizontal/vertical layout conversion and Traditional ↔ Simplified Chinese. '
        'Fully offline — no large language models.',
        '插件支持横竖排转换、支持繁体中文和简体中文互转，完全离线，不调用大语言模型。',
        '外掛支援橫豎排轉換、支援繁體中文和簡體中文互轉，完全離線，不呼叫大型語言模型。'),
    '----Log numbered marker----': _T(
        '---- ({}/{}) {} ----',
        '----（{}/{}）{}----',
        '----（{}/{}）{}----'),
    'Log phase header': _T(
        '—— ({}/{}) {} ——',
        '——（{}/{}）{}——',
        '——（{}/{}）{}——'),
    'Log phase prepare': _T(
        'Preparation',
        '准备',
        '準備'),
    'Log phase processing': _T(
        'Processing',
        '转换处理',
        '轉換處理'),
    'Log phase summary': _T(
        'Summary',
        '处理汇总',
        '處理彙總'),
    'Log book heading: {}': _T('“{}”', '《{}》', '《{}》'),
    'Log label result': _T('Result', '结果', '結果'),
    'Log label time': _T('Time', '用时', '用時'),
    'Log label chars': _T('Chars', '字符', '字元'),
    'Log label replacements': _T('Edits', '替换', '替換'),
    'Log label steps': _T('Steps', '处理', '處理'),
    'Log label preview': _T('Peek', '预览', '預覽'),
    'Log label diagnostics': _T('Notes', '诊断', '診斷'),
    'Log label segmentation': _T('Words', '分词', '分詞'),
    'Log label file': _T('File', '文件', '檔案'),
    'Log label mark': _T('Mark', '标记', '標記'),
    'Log book outcome created: {}': _T(
        'New book “{}”', '新书《{}》', '新書《{}》'),
    'Log book outcome unchanged': _T(
        'Original unchanged, no new book',
        '原书未改，未新建',
        '原書未改，未新建'),
    'Log book chars line: {} {}': _T(
        '{:,} read · {:,} converted',
        '{:,} 已读 · {:,} 已转换',
        '{:,} 已讀 · {:,} 已轉換'),
    'Log replacement summary: {} {}': _T(
        '{:,} hits · {:,} pairs',
        '{:,} 处 · {:,} 组',
        '{:,} 處 · {:,} 組'),
    'Log replacement omitted: {}': _T(
        '… {} more pairs omitted',
        '… 其余 {} 组已略',
        '… 其餘 {} 組已略'),
    'Log diagnostic omitted: {}': _T(
        '… {} more notes omitted',
        '… 其余 {} 条已略',
        '… 其餘 {} 條已略'),
    'Log sum new': _T('New', '新书', '新書'),
    'Log sum unchanged': _T('Kept', '原书未改', '原書未改'),
    'Log sum failed': _T('Failed', '失败', '失敗'),
    'Log sum time': _T('Time', '用时', '用時'),
    'Log sum read': _T('Read', '已读', '已讀'),
    'Log sum converted': _T('Converted', '已转换', '已轉換'),
    'Log sum about': _T('About', '约', '約'),
    'Log wan characters: {}': _T(
        'about {} × 10,000 characters', '{} 万字', '{} 萬字'),
    'Log raw characters: {}': _T('{:,} characters', '{:,} 字', '{:,} 字'),
    'Log under one minute': _T(
        'in under 1 minute', '用时不到 1 分钟', '用時不到 1 分鐘'),
    'Log elapsed labeled: {}': _T('in {}', '用时 {}', '用時 {}'),
    'Log summary rhythm: {} {}': _T('{0}, {1}', '{0}，{1}', '{0}，{1}'),
    'Log chip images: {}': _T(
        'images removed {}', '移除图片 {}', '移除圖片 {}'),
    'Log chip fonts: {}': _T(
        'embedded fonts {}', '嵌入字体 {}', '內嵌字型 {}'),
    'Log chip leading spaces: {}': _T(
        'leading spaces {}', '开头空格 {} 处', '開頭空格 {} 處'),
    'Log chip gap added': _T('paragraph gap added', '段距已加', '段距已加'),
    'Log chip gap kept': _T(
        'paragraph gap already present', '段距未加', '段距未加'),
    'Log chip bilingual': _T('bilingual', '双语', '雙語'),
    'Log chip quotation western': _T(
        'Western quotes', '西式引号', '西式引號'),
    'Log chip quotation east asian': _T(
        'East Asian quotes', '东亚引号', '東亞引號'),
    'Log chip horizontal': _T('horizontal', '横排', '橫排'),
    'Log chip vertical': _T('vertical', '竖排', '豎排'),
    'Log chip punctuation': _T('punctuation', '标点', '標點'),
    'Log chip serif': _T('serif', '宋体', '宋體'),
    'Log chip sans': _T('sans', '黑体', '黑體'),
    'Log chip mediawiki': _T(
        'MediaWiki post-processing', 'MediaWiki后处理', 'MediaWiki後處理'),
    'Log chip phrases': _T('phrases', '惯用词', '慣用詞'),
    'Log chip metadata': _T('book info', '书籍信息', '書籍資訊'),
    'Log chip jieba': _T('segmentation', '分词', '分詞'),
    'Log chip ocr': _T('image text', '图片识别', '圖片識別'),
    'Log chip suffix: {}': _T('suffix {}', '后缀 {}', '後綴 {}'),
    'Log book result divider': _T(
        'Results for “{}”',
        '《{}》处理结果',
        '《{}》處理結果'),
    '----Log book info----': _T(
        '---- Book info ----',
        '----本书处理信息----',
        '----本書處理資訊----'),
    '----Log applied steps----': _T(
        '----Steps applied----',
        '----本次已处理----',
        '----本次已處理----'),
    'Log removed leading spaces: {}': _T(
        'Removed opening spaces from {} places in the text.',
        '已移除段落开头空格（{} 处）。',
        '已移除段落開頭空格（{} 處）。'),
    'Log leading spaces none': _T(
        'Checked opening spaces; none needed removing.',
        '已检查段落开头空格，没有需要移除的空格。',
        '已檢查段落開頭空格，沒有需要移除的空格。'),
    'Log paragraph gap added': _T(
        'Added a 0.8em gap under paragraphs that had no spacing.',
        '已为没有间距的段落增加 0.8em 下边距。',
        '已為沒有間距的段落增加 0.8em 下邊距。'),
    'Log paragraph gap kept': _T(
        'Checked paragraph spacing. Existing space was already greater than 0, so none was added.',
        '已检查段落间距：上下外边距已大于 0，未再增加，避免越加越大。',
        '已檢查段落間距：上下外邊距已大於 0，未再增加，避免越加越大。'),
    'Log removed embedded fonts: {}': _T(
        'Removed {} embedded font file(s).',
        '已移除嵌入字体（{} 个）。',
        '已移除嵌入字體（{} 個）。'),
    'Log embedded fonts none': _T(
        'Checked embedded fonts; none to remove.',
        '已检查嵌入字体，没有可移除的字体。',
        '已檢查嵌入字體，沒有可移除的字體。'),
    'Log removed images: {}': _T(
        'Removed {} image(s) from the book.',
        '已移除书中的图片（{} 张）。',
        '已移除書中的圖片（{} 張）。'),
    'Log images none': _T(
        'Checked images; none to remove.',
        '已检查书中的图片，没有可移除的图片。',
        '已檢查書中的圖片，沒有可移除的圖片。'),
    'Log bilingual applied': _T(
        'Added bilingual lines (converted text with the original below).',
        '已加入双语对照（转换后的文字下方保留原文）。',
        '已加入雙語對照（轉換後的文字下方保留原文）。'),
    'Log quotation western': _T(
        'Converted quotation marks to Western style.',
        '已将引号转为西式。',
        '已將引號轉為西式。'),
    'Log quotation east asian': _T(
        'Converted quotation marks to East Asian style.',
        '已将引号转为东亚式。',
        '已將引號轉為東亞式。'),
    'Log orientation horizontal': _T(
        'Set the text direction to horizontal.',
        '已将排版改为横排。',
        '已將排版改為橫排。'),
    'Log orientation vertical': _T(
        'Set the text direction to vertical.',
        '已将排版改为竖排。',
        '已將排版改為直排。'),
    'Log punctuation applied': _T(
        'Adjusted punctuation for the text direction.',
        '已按文字方向调整标点。',
        '已按文字方向調整標點。'),
    'Log cjk font serif': _T(
        'Unified the Chinese font to a Song / serif style.',
        '已将中文字体统一为宋体风格。',
        '已將中文字體統一為宋體風格。'),
    'Log cjk font sans': _T(
        'Unified the Chinese font to a Hei / sans style.',
        '已将中文字体统一为黑体风格。',
        '已將中文字體統一為黑體風格。'),
    'Log mediawiki applied': _T(
        'After OpenCC, replaced Wikipedia regional words of two characters or more.',
        '已在 OpenCC 之后只替换了两个字及以上的维基地区用词。',
        '已在 OpenCC 之後只替換了兩個字及以上的維基地區用詞。'),
    'Log target phrases applied': _T(
        'Used regional phrases for the target locale.',
        '已使用目标地区的惯用词。',
        '已使用目標地區的慣用詞。'),
    'Log metadata applied': _T(
        'Converted the book information (title, authors, and similar fields).',
        '已转换书籍信息（书名、作者等）。',
        '已轉換書籍資訊（書名、作者等）。'),
    'Log jieba applied': _T(
        'Segmented words before conversion.',
        '已在转换前做分词。',
        '已在轉換前做分詞。'),
    'Log ocr applied': _T(
        'Read Chinese text inside images and included it in the conversion.',
        '已识别图片中的中文并参与转换。',
        '已辨識圖片中的中文並參與轉換。'),
    '----Log conversion stats----': _T(
        '---- Conversion stats ----',
        '----转换统计----',
        '----轉換統計----'),
    '----Log replacements----': _T(
        '---- Replacement stats ----',
        '----替换统计----',
        '----替換統計----'),
    '----Log conversion diagnostics----': _T(
        '---- Conversion diagnostics ----',
        '----转换诊断----',
        '----轉換診斷----'),
    '----Log preview----': _T(
        '---- Preview ----',
        '----预览结果----',
        '----預覽結果----'),
    '----Log Jieba samples----': _T(
        '---- Word-segmentation samples ----',
        '----智能分词样例----',
        '----智慧分詞樣例----'),
    '----Log book info begin----': _T(
        '----Book processing info begin----',
        '----本书处理信息开始----',
        '----本書處理資訊開始----'),
    '----Log book info end----': _T(
        '----Book processing info end----',
        '----本书处理信息结束----',
        '----本書處理資訊結束----'),
    '----Log preview begin----': _T(
        '----Preview result begin----',
        '----预览结果开始----',
        '----預覽結果開始----'),
    '----Log preview end----': _T(
        '----Preview result end----',
        '----预览结果结束----',
        '----預覽結果結束----'),
    '----Log replacements begin----': _T(
        '----Replacement statistics begin----',
        '----替换统计开始----',
        '----替換統計開始----'),
    '----Log replacements end----': _T(
        '----Replacement statistics end----',
        '----替换统计结束----',
        '----替換統計結束----'),
    '----Log conversion stats begin----': _T(
        '----Conversion stats begin----',
        '----转换统计开始----',
        '----轉換統計開始----'),
    '----Log conversion stats end----': _T(
        '----Conversion stats end----',
        '----转换统计结束----',
        '----轉換統計結束----'),
    '----Log conversion diagnostics begin----': _T(
        '----Conversion diagnostics begin----',
        '----转换诊断开始----',
        '----轉換診斷開始----'),
    '----Log conversion diagnostics end----': _T(
        '----Conversion diagnostics end----',
        '----转换诊断结束----',
        '----轉換診斷結束----'),
    'Conversion diagnostics: {} suspicious hits': _T(
        'Please check these {} places:',
        '请留意这 {} 处：',
        '請留意這 {} 處：'),
    'Conversion diagnostics': _T(
        'Please review some converted text',
        '请核对部分转换结果',
        '請核對部分轉換結果'),
    'Conversion completed with suspicious text that may need review.': _T(
        'Conversion finished. A few characters may need a quick look.',
        '转换已完成。有几处文字建议你再看一眼。',
        '轉換已完成。有幾處文字建議你再看一眼。'),
    '  Traditional-only input in Simplified mode: {}': _T(
        '  Traditional characters found while converting to Simplified: {}',
        '  转为简体时发现的繁体字：{}',
        '  轉為簡體時發現的繁體字：{}'),
    '  Ambiguous character fallbacks: {}': _T(
        '  Characters with more than one possible form: {}',
        '  有多种写法的字：{}',
        '  有多種寫法的字：{}'),
    '  Mixed input: {} (context: {})': _T(
        '  Mixed script: {} (nearby text: {})',
        '  简繁混用：{}（附近文字：{}）',
        '  簡繁混用：{}（附近文字：{}）'),
    '  Ambiguous fallback: {} → {}': _T(
        '  One character, several forms: {} → {}',
        '  一字多形，采用常用写法：{} → {}',
        '  一字多形，採用常用寫法：{} → {}'),
    '… and {} more samples not shown': _T(
        '… and {} more samples not shown',
        '……另有 {} 条样例未列出',
        '……另有 {} 條樣例未列出'),
    'Conversion stats total characters: {}': _T(
        'Total characters: {}',
        '总字符数：{}',
        '總字元數：{}'),
    'Conversion stats converted characters: {}': _T(
        'Converted characters: {}',
        '已转换字符：{}',
        '已轉換字元：{}'),
    'Conversion stats replacement hits: {}': _T(
        'OpenCC replacement hits: {}',
        'OpenCC 替换命中：{}',
        'OpenCC 替換命中：{}'),
    'Conversion stats process time: {}': _T(
        'Process time: {}',
        '处理耗时：{}',
        '處理耗時：{}'),
    'Comments conversion info header': _T(
        'Conversion info',
        '转换信息',
        '轉換資訊'),
    'Comments credit': _T(
        'Converted by 简繁转换',
        '由「简繁转换」转换',
        '由「簡繁轉換」轉換'),
    'Comments label direction': _T('Direction', '方向', '方向'),
    'Comments label when': _T('When', '时间', '時間'),
    'Comments label version': _T('Version', '版本', '版本'),
    'Comments version value: {} {}': _T(
        '{0} · OpenCC {1}',
        '{0} · OpenCC {1}',
        '{0} · OpenCC {1}'),
    'Comments conversion direction: {}': _T(
        'Conversion direction: {}',
        '转换方向：{}',
        '轉換方向：{}'),
    'Comments direction trad to simp: {} → {}': _T(
        'Traditional → Simplified ({} → {})',
        '繁体 → 简体（{} → {}）',
        '繁體 → 簡體（{} → {}）'),
    'Comments direction simp to trad: {} → {}': _T(
        'Simplified → Traditional ({} → {})',
        '简体 → 繁体（{} → {}）',
        '簡體 → 繁體（{} → {}）'),
    'Comments direction trad to trad: {} → {}': _T(
        'Traditional → Traditional ({} → {})',
        '繁体 → 繁体（{} → {}）',
        '繁體 → 繁體（{} → {}）'),
    'Progress percent': _T(
        '{}%',
        '{}%',
        '{}%'),
    'Progress elapsed': _T(
        'Elapsed {}',
        '已用 {}',
        '已用 {}'),
    'Progress eta': _T(
        'ETA {}',
        '剩余约 {}',
        '剩餘約 {}'),
    'Progress chars': _T(
        'Chars {} / converted {}',
        '字符 {} / 已转换 {}',
        '字元 {} / 已轉換 {}'),
    'Batch conversion stats summary': _T(
        'Batch totals — time {}, characters {}, converted {}',
        '批处理合计 — 耗时 {}，字符 {}，已转换 {}',
        '批處理合計 — 耗時 {}，字元 {}，已轉換 {}'),
    'OpenCC replacements: {} hits, {} unique pairs': _T(
        'OpenCC replacements: {} hits, {} unique pairs',
        'OpenCC 替换：共 {} 处，{} 组不同词对',
        'OpenCC 替換：共 {} 處，{} 組不同詞對'),
    '… and {} more unique pairs not shown': _T(
        '… and {} more unique pairs not shown',
        '……另有 {} 组未列出',
        '……另有 {} 組未列出'),
    'No OpenCC replacements recorded for this book.': _T(
        'No OpenCC replacements recorded for this book.',
        '本书未记录 OpenCC 词汇替换。',
        '本書未記錄 OpenCC 詞彙替換。'),
    '----Log summary begin----': _T(
        '----Processing summary begin----',
        '----处理汇总开始----',
        '----處理彙總開始----'),
    '----Log summary end----': _T(
        '----Processing summary end----',
        '----处理汇总结束----',
        '----處理彙總結束----'),
    'Preview length limit: {} characters': _T(
        'Preview length limit: {} characters',
        '预览字数上限：{} 字',
        '預覽字數上限：{} 字'),
    'Preview truncated hint': _T(
        'Preview text was truncated at the limit above.',
        '预览正文已在上述字数处截断。',
        '預覽正文已在上述字數處截斷。'),
    'Preview file header': _T(
        'File: {} (first {} characters)',
        '文件：{}（前 {} 字）',
        '檔案：{}（前 {} 字）'),
    'Preview file header full': _T(
        'File: {}',
        '文件：{}',
        '檔案：{}'),
    'File: ': _T('File: ', '文件：', '檔案：'),
    'Changed files: ': _T('Changed files: ', '已更改文件：', '已變更檔案：'),
    'No text excerpt available.': _T(
        'No text excerpt available.', '无文字预览。', '無文字預覽。'),
    'Unknown': _T('Unknown', '未知', '未知'),
    'No changes (originals kept):': _T(
        'No changes (originals kept):', '无更改（保留原书）：', '無變更（保留原書）：'),
    'Failed:': _T('Failed:', '失败：', '失敗：'),
    'Created 1 new book in the library:': _T(
        'Created 1 new book in the library:',
        '已在书库中新建 1 本书：',
        '已在書庫中新建 1 本書：'),
    'Created {} new books in the library:': _T(
        'Created {} new books in the library:',
        '已在书库中新建 {} 本书：',
        '已在書庫中新建 {} 本書：'),
    'Failed: {}': _T('Failed: {}', '失败：{}', '失敗：{}'),
    'Conversion succeeded. The new book is already in your library. Open the library and check the most recently added book (sort by Date).': _T(
        'Conversion succeeded. The new book is already in your library. Open the library and check the most recently added book (sort by Date).',
        '转换已成功，新书已加入书库。请打开书库，按「日期」排序或查看最新一本书即可。',
        '轉換已成功，新書已加入書庫。請開啟書庫，按「日期」排序或查看最新一本書即可。'),
    'Conversion succeeded. {} new books are already in your library. Open the library and check the most recently added entries (sort by Date).': _T(
        'Conversion succeeded. {} new books are already in your library. Open the library and check the most recently added entries (sort by Date).',
        '转换已成功，{} 本新书已加入书库。请打开书库，按「日期」排序或查看最新书籍即可。',
        '轉換已成功，{} 本新書已加入書庫。請開啟書庫，按「日期」排序或查看最新書籍即可。'),
    'Changed Files': _T('Changed Files', '已更改的文件', '已變更的檔案'),
    'See what changed': _T('See what changed', '查看更改', '查看變更'),
    'Close': _T('Close', '关闭', '關閉'),
    'Plugin version: ': _T('Plugin version: ', '插件版本：', '外掛版本：'),
    'Configuration file: ': _T('Configuration file: ', '配置文件：', '設定檔：'),
    'Output direction: ': _T('Output direction: ', '输出方向：', '輸出方向：'),
    'No change': _T('No change', '不更改', '不變更'),
    'No Change': _T('No Change', '不更改', '不變更'),
    'Traditional->Simplified': _T('Traditional->Simplified', '繁体→简体', '繁體→簡體'),
    'Simplified->Traditional': _T('Simplified->Traditional', '简体→繁体', '簡體→繁體'),
    'Traditional->Traditional': _T('Traditional->Traditional', '繁体→繁体', '繁體→繁體'),
    'Input locale: ': _T('Input locale: ', '输入地区：', '輸入地區：'),
    'Output locale: ': _T('Output locale: ', '输出地区：', '輸出地區：'),
    'Use destination phrases: ': _T('Use destination phrases: ', '使用目标惯用语：', '使用目標慣用語：'),
    'Quotation Mark Style: ': _T('Quotation Mark Style: ', '引号样式：', '引號樣式：'),
    'Western': _T('Western', '西式', '西式'),
    'East Asian': _T('East Asian', '东亚', '東亞'),
    'Text direction: ': _T('Text direction: ', '文字方向：', '文字方向：'),
    'Update punctuation to match text direction: ': _T(
        'Update punctuation to match text direction: ',
        '更新标点以匹配文字方向：', '更新標點以符合文字方向：'),
    'Output directory: Overwrite existing file': _T(
        'Output directory: Overwrite existing file', '输出目录：覆盖现有文件', '輸出目錄：覆寫現有檔案'),
    'Output directory: Same directory as input file': _T(
        'Output directory: Same directory as input file',
        '输出目录：与输入文件相同目录', '輸出目錄：與輸入檔案相同目錄'),
    'Output directory: ': _T('Output directory: ', '输出目录：', '輸出目錄：'),
    'Output file basename suffix: ': _T(
        'Output file basename suffix: ', '输出文件主名后缀：', '輸出檔案主檔名後綴：'),
    ' File(s) will be converted:': _T(' File(s) will be converted:', ' 个文件将被转换：', ' 個檔案將被轉換：'),
    'Convert Chinese characters between traditional/simplified types and/or change text style.\n'
    'Generally run as: calibre-debug --run-plugin "Chinese Conversion · 简繁转换" -- [options] ebook-filepath\n'
    'Plugin Version: ': _T(
        'Convert Chinese characters between traditional/simplified types and/or change text style.\n'
        'Generally run as: calibre-debug --run-plugin "Chinese Conversion · 简繁转换" -- [options] ebook-filepath\n'
        'Plugin Version: ',
        '在繁体/简体中文及其他文字样式之间转换。\n'
        '通常运行：calibre-debug --run-plugin "Chinese Conversion · 简繁转换" -- [选项] 电子书路径\n'
        '插件版本：',
        '在繁體/簡體中文及其他文字樣式之間轉換。\n'
        '通常執行：calibre-debug --run-plugin "Chinese Conversion · 简繁转换" -- [選項] 電子書路徑\n'
        '外掛版本：'),
    'Set to the ebook origin locale if known (Default: cn)': _T(
        'Set to the ebook origin locale if known (Default: cn)',
        '若已知，设置电子书来源地区（默认：cn）', '若已知，設定電子書來源地區（預設：cn）'),
    'Set to the ebook target locale (Default: cn)': _T(
        'Set to the ebook target locale (Default: cn)',
        '设置电子书目标地区（默认：cn）', '設定電子書目標地區（預設：cn）'),
    'Set to the ebook conversion direction (Default: none)': _T(
        'Set to the ebook conversion direction (Default: none)',
        '设置电子书转换方向（默认：none）', '設定電子書轉換方向（預設：none）'),
    'Convert phrases to target locale versions (Default: False)': _T(
        'Convert phrases to target locale versions (Default: False)',
        '将短语转换为目标地区版本（默认：False）', '將片語轉換為目標地區版本（預設：False）'),
    'Keep original text with converted forms as bilingual annotations (Default: False)': _T(
        'Show converted text with original forms as bilingual annotations below (Default: False)',
        '以转换结果为主并以双语批注在下方显示原文（默认：False）',
        '以轉換結果為主並以雙語批註在下方顯示原文（預設：False）'),
    'Bilingual annotation: ': _T(
        'Bilingual annotation: ', '双语批注：', '雙語批註：'),
    'Set to Western or East Asian (Default: no_change)': _T(
        'Set to Western or East Asian (Default: no_change)',
        '设置为西式或东亚引号（默认：no_change）', '設定為西式或東亞引號（預設：no_change）'),
    'Set to the ebook origin locale if known (Default: no_change)': _T(
        'Set to the ebook origin locale if known (Default: no_change)',
        '设置文字方向（默认：no_change）', '設定文字方向（預設：no_change）'),
    'Update punctuation to match direction change (Default: False)': _T(
        'Update punctuation to match direction change (Default: False)',
        '更新标点以匹配方向更改（默认：False）', '更新標點以符合方向變更（預設：False）'),
    'Print out details as the conversion progresses (Default: False)': _T(
        'Print out details as the conversion progresses (Default: False)',
        '在转换过程中打印详情（默认：False）', '在轉換過程中印出詳情（預設：False）'),
    'Run conversion operations without saving results (Default: False)': _T(
        'Run conversion operations without saving results (Default: False)',
        '运行转换但不保存结果（默认：False）', '執行轉換但不儲存結果（預設：False）'),
    'Do not print anything, ignore warnings - this option overrides the -s option (Default: False)': _T(
        'Do not print anything, ignore warnings - this option overrides the -s option (Default: False)',
        '不打印任何内容，忽略警告（覆盖 -s 选项，默认：False）',
        '不印出任何內容，忽略警告（覆寫 -s 選項，預設：False）'),
    'Set to the ebook output file directory (Default: overwrite existing ebook file)': _T(
        'Set to the ebook output file directory (Default: overwrite existing ebook file)',
        '设置电子书输出目录（默认：覆盖原文件）', '設定電子書輸出目錄（預設：覆寫原檔案）'),
    'Append a suffix to the output file basename (Default: )': _T(
        'Append a suffix to the output file basename (Default: )',
        '为输出文件主名添加后缀（默认：空）', '為輸出檔案主檔名新增後綴（預設：空）'),
    'Force processing by ignoring warnings (e.g. allow overwriting files with no prompt)': _T(
        'Force processing by ignoring warnings (e.g. allow overwriting files with no prompt)',
        '强制处理并忽略警告（例如允许无提示覆盖文件）',
        '強制處理並忽略警告（例如允許無提示覆寫檔案）'),
    'Show the settings based on user cmdline options and exit (Default: False)': _T(
        'Show the settings based on user cmdline options and exit (Default: False)',
        '显示根据命令行选项得出的设置并退出（默认：False）',
        '顯示根據命令列選項得出的設定並結束（預設：False）'),
    'One or more epub and/or azw3 ebook filepaths - UNIX style wildcards accepted': _T(
        'One or more epub and/or azw3 ebook filepaths - UNIX style wildcards accepted',
        '一个或多个 epub 和/或 azw3 电子书路径（支持 UNIX 通配符）',
        '一個或多個 epub 和/或 azw3 電子書路徑（支援 UNIX 萬用字元）'),
    'Output directory not found': _T(
        'Output directory not found', '未找到输出目录', '未找到輸出目錄'),
    'Multiple output directory not found - only one allowed:': _T(
        'Multiple output directory not found - only one allowed:',
        '找到多个输出目录——仅允许一个：', '找到多個輸出目錄——僅允許一個：'),
    'Output directory not a directory': _T(
        'Output directory not a directory', '输出路径不是目录', '輸出路徑不是目錄'),
    'Discarding - Not a file: ': _T(
        'Discarding - Not a file: ', '已丢弃——不是文件：', '已捨棄——不是檔案：'),
    "Discarding - Does not end in '.epub' or '.azw3': ": _T(
        "Discarding - Does not end in '.epub' or '.azw3': ",
        "已丢弃——扩展名不是 '.epub' 或 '.azw3'：",
        "已捨棄——副檔名不是 '.epub' 或 '.azw3'："),
    'The input/output/direction combination selected is not supported.\n Please use a different input/output/direction combination': _T(
        'The input/output/direction combination selected is not supported.\n Please use a different input/output/direction combination',
        '所选输入/输出/方向组合不受支持。\n请使用其他组合。',
        '所選輸入/輸出/方向組合不受支援。\n請使用其他組合。'),
    'No hanzi conversion': _T('No hanzi conversion', '不进行汉字转换', '不進行漢字轉換'),
    'Using opencc-python conversion configuration file: ': _T(
        'Using opencc-python conversion configuration file: ',
        '使用 opencc-python 转换配置文件：', '使用 opencc-python 轉換設定檔：'),
    'No output directory specified, original ebook file will be overwritten. Is this OK? [N] or Y: ': _T(
        'No output directory specified, original ebook file will be overwritten. Is this OK? [N] or Y: ',
        '未指定输出目录，将覆盖原电子书文件。是否继续？[N] 或 Y：',
        '未指定輸出目錄，將覆寫原電子書檔案。是否繼續？[N] 或 Y：'),
    'Exiting without changes': _T('Exiting without changes', '退出，未做任何更改', '結束，未做任何變更'),
    'No ebook files specified!': _T('No ebook files specified!', '未指定电子书文件！', '未指定電子書檔案！'),
    'Converting ebook: ': _T('Converting ebook: ', '正在转换电子书：', '正在轉換電子書：'),
    'Changed': _T('Changed', '已更改', '已變更'),
    'Unchanged - No file written': _T(
        'Unchanged - No file written', '未更改——未写入文件', '未變更——未寫入檔案'),
    '   Overwriting file with changes: ': _T(
        '   Overwriting file with changes: ', '   正在用更改覆盖文件：', '   正在用變更覆寫檔案：'),
    '   --- TEST MODE - No Changes Written': _T(
        '   --- TEST MODE - No Changes Written', '   --- 测试模式——未写入更改', '   --- 測試模式——未寫入變更'),
    '   Saving file to: ': _T('   Saving file to: ', '   正在保存到：', '   正在儲存到：'),
    'Chinese Conversion · 简繁转换': _T(
        'Chinese Conversion · 简繁转换', 'Chinese Conversion · 简繁转换', 'Chinese Conversion · 簡繁轉換'),
    'No library open': _T('No library open', '未打开书库', '未開啟書庫'),
    'Open a calibre library first.': _T(
        'Open a calibre library first.', '请先打开 calibre 书库。', '請先開啟 calibre 書庫。'),
    'No books selected': _T('No books selected', '未选中书籍', '未選取書籍'),
    'Select one or more books in the library, then run Chinese Conversion.': _T(
        'Select one or more books in the library, then run Chinese Conversion.',
        '在书库中选中一本或多本书，然后运行简繁中文转换。',
        '在書庫中選取一本或多本書，然後執行簡繁中文轉換。'),
    'No conversion options were selected.': _T(
        'Choose at least one conversion option, then try again.',
        '请至少选择一项转换选项，然后再试。',
        '請至少選擇一項轉換選項，然後再試。'),
    'Skipped (no EPUB/AZW3):': _T(
        'Skipped (no EPUB/AZW3):', '已跳过（无 EPUB/AZW3）：', '已略過（無 EPUB/AZW3）：'),
    'Conversion complete': _T('Conversion complete', '转换完成', '轉換完成'),
    'Converted text in one book:': _T(
        'Converted text in one book:', '已转换 1 本书中的文字：', '已轉換 1 本書中的文字：'),
    'Converted text in {} books:': _T(
        'Converted text in {} books:', '已转换 {} 本书中的文字：', '已轉換 {} 本書中的文字：'),
    'Failed to convert one or more books, click "Show details" for more info': _T(
        'Failed to convert one or more books, click "Show details" for more info',
        '有一本或多本书转换失败，点击“显示详情”了解更多信息',
        '有一本或多本書轉換失敗，點擊「顯示詳情」了解更多資訊'),
    'Convert traditional/simplified Chinese in selected books': _T(
        'Convert traditional/simplified Chinese in selected books',
        '转换所选书籍中的简繁中文',
        '轉換所選書籍中的簡繁中文'),
    'None of the selected books have an EPUB or AZW3 format.': _T(
        'None of the selected books have an EPUB or AZW3 format.',
        '所选书籍中没有 EPUB 或 AZW3 格式。',
        '所選書籍中沒有 EPUB 或 AZW3 格式。'),
    'The output configuration selected is not supported.\n Please use a different Input/Output Language Styles combination': _T(
        'This language combination cannot be converted. Please choose another conversion direction.',
        '当前的语言组合无法转换，请另选一种转换方向。',
        '目前的語言組合無法轉換，請另選一種轉換方向。'),
    'About': _T('About', '关于', '關於'),
    "What's new": _T("What's new ↗", '新版本说明 ↗', '新版本說明 ↗'),
    'Check for updates': _T('New version features ↗', '新版本功能 ↗', '新版本功能 ↗'),
    'Open release notes confirm': _T(
        'This will open the Nowtiny page for this plugin in your browser.',
        '将在浏览器中打开 Nowtiny 页面，查看本插件的新版本说明。',
        '將在瀏覽器中開啟 Nowtiny 頁面，查看此外掛的新版本說明。'),
    'Open in browser': _T('Open in browser ↗', '在浏览器中打开 ↗', '在瀏覽器中開啟 ↗'),
    'About Chinese Conversion · 简繁转换': _T(
        'About Chinese Conversion · 简繁转换',
        '关于 Chinese Conversion · 简繁转换',
        '關於 Chinese Conversion · 簡繁轉換'),
    'Version {}': _T('Version {}', '版本 {}', '版本 {}'),
    'Version: {}': _T('Version: {}', '版本：{}', '版本：{}'),
    'About latest update': _T(
        'Latest update ({date}): {note}',
        '最新更新（{date}）：{note}',
        '最新更新（{date}）：{note}'),
    'About whats new': _T(
        'The conversion lexicon was upgraded.',
        '转换词库已升级。',
        '轉換詞庫已升級。'),
    'Plugin description': _T(
        'An offline Simplified–Traditional conversion, with no LLM involved. '
        'Extras include a bilingual view that shows both scripts together, '
        'removing images, spaces at the start of a paragraph, and embedded fonts, '
        'and a mode that converts every character. '
        'The aim is a simple, free, and easy ebook conversion. EPUB currently works best.',
        '离线无LLM干扰的简繁转换方案：支持多项增强功能如双语模式（同时展示简繁文字），'
        '移除图片、段落开头空格、内嵌字体，强制转换所有文字模式等多个细节增强。'
        '力图成为简单、免费、好用的电子书简繁转换方案，目前Epub格式效果最优。',
        '離線無LLM干擾的簡繁轉換方案：支援多項增強功能如雙語模式（同時展示簡繁文字），'
        '移除圖片、段落開頭空格、內嵌字型，強制轉換所有文字模式等多個細節增強。'
        '力圖成為簡單、免費、好用的電子書簡繁轉換方案，目前Epub格式效果最優。'),
    'About MobileRead link': _T(
        '<a href="{url}">MobileRead release thread</a>',
        '<a href="{url}">MobileRead 发布帖</a>',
        '<a href="{url}">MobileRead 發佈帖</a>',
        '<a href="{url}">MobileRead 發佈帖</a>'),
    'About recent updates link': _T(
        '<a href="{url}">Recent updates</a>',
        '<a href="{url}">最近更新</a>',
        '<a href="{url}">最近更新</a>'),
    'About last updated': _T(
        'Last updated: {}',
        '最后更新：{}',
        '最後更新：{}'),
    'About welcome first run': _T(
        'Quick start:\n'
        '1. Add Chinese Conversion to the main toolbar (Preferences → Toolbars & menus).\n'
        '2. Select one or more EPUB/AZW3 books in your library.\n'
        '3. Click the button, choose options, then Start Processing.\n'
        '4. When finished, open the new library entry (the original book is unchanged).',
        '快速上手：\n'
        '1. 在「偏好设置 → 工具栏和菜单」中将「简繁中文转换」加入主工具栏。\n'
        '2. 在书库中选中一本或多本 EPUB/AZW3 书籍。\n'
        '3. 点击插件按钮，选好选项后点「开始处理」。\n'
        '4. 完成后在书库中查看新书（原书不变）。',
        '快速上手：\n'
        '1. 在「偏好設定 → 工具列和選單」中將「簡繁中文轉換」加入主工具列。\n'
        '2. 在書庫中選取一本或多本 EPUB/AZW3 書籍。\n'
        '3. 點擊外掛按鈕，選好選項後點「開始處理」。\n'
        '4. 完成後在書庫中查看新書（原書不變）。',
        '快速上手：\n'
        '1. 在「偏好設定 → 工具列和選單」中將「簡繁中文轉換」加入主工具列。\n'
        '2. 在書庫中選取一本或多本 EPUB/AZW3 書籍。\n'
        '3. 點擊外掛按鈕，選好選項後點「開始處理」。\n'
        '4. 完成後在書庫中查看新書（原書不變）。'),
    'About offline highlight': _T(
        'Ebook conversion stays fully offline with OpenCC. Only the optional ZhConvert short-text '
        'window sends user-entered text online.',
        '电子书转换仍由 OpenCC 完全离线完成；仅可选的繁化姬短文本窗口会发送用户输入的文字。',
        '電子書轉換仍由 OpenCC 完全離線完成；僅可選的繁化姬短文字視窗會傳送使用者輸入的文字。'),
    'About features': _T(
        'About features',
        '主要功能',
        '主要功能'),
    'About features list': _T(
        '• Traditional ↔ Simplified, plus regional Traditional wording (Mainland / Hong Kong / Taiwan)\n'
        '• Hong Kong ↔ Taiwan Traditional conversion; Hong Kong / Taiwan phrase modes where supported\n'
        '• Quotation marks, left-to-right / top-to-bottom layout, and punctuation\n'
        '• Batch convert EPUB/AZW3 in the library; adds new books, originals unchanged\n'
        '• Optional ZhConvert online window for manually entered short text (never reads books)\n'
        '• Library conversion log shows character counts, process time, and OpenCC replacement statistics\n'
        '• Optional conversion summary stored in book Comments; OpenCC ver.1.4.3-dev dictionaries; UI: English, Simplified Chinese, Traditional (Taiwan / Hong Kong), Japanese, Vietnamese',
        '• 繁体 ↔ 简体，以及繁体地区用词互转（大陆 / 香港 / 台湾）\n'
        '• 香港 ↔ 台湾繁体互转；简繁/繁简流程中支持香港、台湾惯用词语模式\n'
        '• 引号样式、从左到右/从上到下的排版与标点调整\n'
        '• 在书库中批量处理 EPUB / AZW3；生成新书，不修改原书\n'
        '• 可选的繁化姬在线短文本窗口，仅处理手动输入的文字（不读取书籍）\n'
        '• 书库转换日志展示字符数、耗时与 OpenCC 替换统计\n'
        '• 可选将转换摘要写入书籍简介；OpenCC ver.1.4.3-dev 词库；界面可选 English / 简体中文 / 繁体（台湾）/ 繁体（香港）/ 日本語 / Tiếng Việt',
        '• 繁體 ↔ 簡體，以及繁體地區用詞互轉（大陸 / 香港 / 臺灣）\n'
        '• 香港 ↔ 臺灣繁體互轉；簡繁/繁簡流程中支援香港、臺灣慣用詞語模式\n'
        '• 引號樣式、從左到右/從上到下的排版與標點調整\n'
        '• 在書庫中批次處理 EPUB / AZW3；產生新書，不修改原書\n'
        '• 可選的繁化姬線上短文字視窗，僅處理手動輸入的文字（不讀取書籍）\n'
        '• 書庫轉換日誌展示字元數、耗時與 OpenCC 替換統計\n'
        '• 可選將轉換摘要寫入書籍簡介；OpenCC ver.1.4.3-dev 詞庫；介面可選 English / 簡體中文 / 繁體（台灣）/ 繁體（香港）/ 日本語 / Tiếng Việt'),
    'About quick start': _T(
        'About quick start',
        '快速上手',
        '快速上手'),
    'About quick start steps': _T(
        '1. In calibre, add this plugin to the main toolbar (Preferences → Toolbars & menus).\n'
        '2. Select one or more books (EPUB or AZW3) in your library.\n'
        '3. Click Chinese Conversion, choose options, then Start Processing.\n'
        '4. When finished, find the new copy in your library (the original book is unchanged).',
        '1. 在 calibre「偏好设置 → 工具栏和菜单」中，把本插件加到主工具栏。\n'
        '2. 在书库选中一本或多本书（需为 EPUB 或 AZW3）。\n'
        '3. 点击「简繁中文转换」，选好选项后点「开始处理」。\n'
        '4. 完成后在书库中查看新书（原书不变）。',
        '1. 在 calibre「偏好設定 → 工具列和選單」中，把本外掛加到主工具列。\n'
        '2. 在書庫選取一本或多本書（需為 EPUB 或 AZW3）。\n'
        '3. 點擊「簡繁中文轉換」，選好選項後點「開始處理」。\n'
        '4. 完成後在書庫中查看新書（原書不變）。'),
    'About lineage': _T(
        'Developed from Hopkins’ Chinese Text Conversion plugin for calibre.\n'
        'This community fork (module: chinese_text_conversion) runs from the library toolbar; '
        'the original used the book editor plugin menu (module: chinese_text).\n'
        'https://github.com/Hopkins1/TradSimpChinese',
        '本插件在 Hopkins 的 Chinese Text Conversion（calibre 简繁转换插件）基础上继续开发。\n'
        '本社区维护版（模块名 chinese_text_conversion）从书库主工具栏启动；'
        '原版从编辑书籍的插件菜单启动（模块名 chinese_text）。\n'
        'https://github.com/Hopkins1/TradSimpChinese',
        '本外掛在 Hopkins 的 Chinese Text Conversion（calibre 簡繁轉換外掛）基礎上繼續開發。\n'
        '本社群維護版（模組名 chinese_text_conversion）從書庫主工具列啟動；'
        '原版從編輯書籍的外掛選單啟動（模組名 chinese_text）。\n'
        'https://github.com/Hopkins1/TradSimpChinese'),
    'About release': _T('Release', '发布', '發佈'),
    'About release body': _T(
        'Release thread:\n'
        'https://www.mobileread.com/forums/showthread.php?t=373788\n'
        'Catalog status: not yet listed in the official calibre plugin catalog.',
        '发布地址：\n'
        'https://www.mobileread.com/forums/showthread.php?t=373788\n'
        '索引状态：暂未进入 calibre 插件索引。',
        '發佈地址：\n'
        'https://www.mobileread.com/forums/showthread.php?t=373788\n'
        '索引狀態：暫未進入 calibre 外掛索引。'),
    'About maintainer': _T('Maintainer', '维护者', '維護者'),
    'About maintainer body': _T(
        'Sheldon (community fork of Hopkins1).\n'
        'Also maintains Ask AI Plugin — '
        'https://www.mobileread.com/forums/showthread.php?p=4547202#post4547202',
        'Sheldon（Hopkins1 社区分支维护）。\n'
        '同时在维护：Ask AI Plugin — '
        'https://www.mobileread.com/forums/showthread.php?p=4547202#post4547202',
        'Sheldon（Hopkins1 社群分支維護）。\n'
        '同時在維護：Ask AI Plugin — '
        'https://www.mobileread.com/forums/showthread.php?p=4547202#post4547202'),
    'About maintenance goals': _T(
        'Maintenance goals', '维护目标', '維護目標'),
    'About maintenance goals list': _T(
        '• Improve ease of use\n'
        '• Convert by adding new library books, without modifying originals\n'
        '• Library GUI toolbar plugin instead of a hard-to-find editor-only entry',
        '• 提升插件的易用性\n'
        '• 以新增书籍方式完成转换，不破坏原有文件\n'
        '• 从编辑模式中难以定位的入口，改为书库 GUI 插件，更加方便易于调用',
        '• 提升外掛的易用性\n'
        '• 以新增書籍方式完成轉換，不破壞原有檔案\n'
        '• 從編輯模式中難以定位的入口，改為書庫 GUI 外掛，更加方便易於呼叫'),
    'Got it': _T('Got it', '知道了', '知道了'),
    'About recommendations heading': _T(
        'Nowtiny calibre plugin recommendations',
        'Nowtiny calibre 插件推荐',
        'Nowtiny calibre 外掛推薦',
        'Nowtiny calibre 外掛推薦'),
    'About section divider': _T('---', '---', '---', '---'),
    'About recommendation Markdown title': _T(
        'Markdown (for calibre)',
        'Markdown（for calibre）',
        'Markdown（for calibre）',
        'Markdown（for calibre）'),
    'About recommendation Markdown desc': _T(
        'Convert books to Markdown text files and export them to a folder.',
        '把书转成 Markdown 文本并导出到文件夹。',
        '把書轉成 Markdown 文字並匯出到資料夾。'),
    'About recommendation Ask AI title': _T(
        'Ask AI Plugin (for calibre)',
        'Ask AI Plugin（for calibre）',
        'Ask AI Plugin（for calibre）',
        'Ask AI Plugin（for calibre）'),
    'About recommendation Ask AI desc': _T(
        'Ask AI questions while reading and managing ebooks.',
        '在阅读和管理电子书时向 AI 提问。',
        '在閱讀和管理電子書時向 AI 提問。'),
    'About recommendation Simple Goal title': _T(
        'Simple Goal (for calibre)',
        'Simple Goal（for calibre）',
        'Simple Goal（for calibre）',
        'Simple Goal（for calibre）'),
    'About recommendation Simple Goal desc': _T(
        'Keep a short list of books you are reading. Mark them complete or sync progress, and see the overall total.',
        '记下正在读的一小份书单，手动标为读完或自动同步进度，并统计总进度。',
        '記下正在讀的一小份書單，手動標為讀完或自動同步進度，並統計總進度。'),
    'About recommendation Booktoast title': _T(
        'Booktoast (for calibre)',
        'Booktoast（for calibre）',
        'Booktoast（for calibre）'),
    'About recommendation Booktoast desc': _T(
        'When calibre opens, it randomly shows a highlight from your past reading.',
        '打开 calibre 时随机展示过往的高亮文字。',
        '打開 calibre 時隨機展示過往的高亮文字。'),
    'About recommendation Ebbinghaus title': _T(
        'Ebbinghaus (for calibre)',
        'Ebbinghaus（for calibre）',
        'Ebbinghaus（for calibre）'),
    'About recommendation Ebbinghaus desc': _T(
        'Memorize highlighted sentences with the Ebbinghaus forgetting curve.',
        '用艾宾浩斯遗忘曲线记忆高亮句子。',
        '用艾賓浩斯遺忘曲線記憶高亮句子。'),
    'About recommendation No Updates title': _T(
        'No Update (for calibre)',
        'No Update（for calibre）',
        'No Update（for calibre）'),
    'About recommendation No Updates desc': _T(
        'Turn off calibre\'s new-version reminder in one click. Plugin update notices stay on.',
        '一键关闭 calibre 的新版本更新提醒，不影响插件更新通知。',
        '一鍵關閉 calibre 的新版本更新提醒，不影響外掛更新通知。'),
    'About recommendation Pagelook title': _T(
        'Pagelook (for calibre)',
        'Pagelook（for calibre）',
        'Pagelook（for calibre）'),
    'About recommendation Pagelook desc': _T(
        'Easily set line height instantly. Sets the calibre viewer reading layout the way Apple Books does.',
        '轻松立刻设置行距。用 Apple Books 的方式设置 calibre 阅读器版式。',
        '輕鬆立刻設定行距。用 Apple Books 的方式設定 calibre 閱讀器版式。'),
    'About also from Nowtiny': _T(
        'Also from Nowtiny',
        'Nowtiny 的其他工具',
        'Nowtiny 的其他工具'),
    'About recommendation iOS title': _T(
        'Trad&Simp Chinese Conversion (iOS)',
        'Trad&Simp 简繁转换（iOS）',
        'Trad&Simp 簡繁轉換（iOS）'),
    'About recommendation iOS desc': _T(
        'An offline ebook app for Traditional and Simplified Chinese, with bilingual proofreading',
        '离线，可双语校对的电子书简繁转换App',
        '離線，可雙語校對的電子書簡繁轉換App'),
    'About recommendation LoveLetter title': _T(
        'LoveLetter (iOS)',
        'LoveLetter（iOS）',
        'LoveLetter（iOS）'),
    'About recommendation LoveLetter desc': _T(
        'Write letters to an AI pen pal',
        '和AI交笔友，写信',
        '和AI交筆友，寫信'),
    'About recommendation Sticker Cal title': _T(
        'Sticker Cal (iOS)',
        'Sticker Cal（iOS）',
        'Sticker Cal（iOS）'),
    'About recommendation Sticker Cal desc': _T(
        'A sticker calendar. Photos turn into stickers automatically',
        '贴纸日历，拍照后自动生成贴纸',
        '貼紙日曆，拍照後自動生成貼紙'),
    'About recommendation Sillycard title': _T(
        'Sillycard on Phone (iOS)',
        'Sillycard on Phone（iOS）',
        'Sillycard on Phone（iOS）'),
    'About recommendation Sillycard desc': _T(
        'An app for organizing and editing Silly Tavern character cards',
        '整理、编辑Silly Tavern角色卡App',
        '整理、編輯Silly Tavern角色卡App'),
    'About recommendation Churchill Cards title': _T(
        'Churchill Cards (iOS)',
        'Churchill Cards（iOS）',
        'Churchill Cards（iOS）'),
    'About recommendation Churchill Cards desc': _T(
        'An iPhone card game in the style of Churchill Solitaire',
        '类似 Churchill Solitaire 的 iPhone 纸牌',
        '類似 Churchill Solitaire 的 iPhone 紙牌'),
    'About recommendation What is this called title': _T(
        'What is this called? (iOS)',
        'What is this called?（iOS）',
        'What is this called?（iOS）'),
    'About recommendation What is this called desc': _T(
        'A recording tool for word-guessing games',
        '猜单词游戏录制工具',
        '猜單詞遊戲錄製工具'),
    'About recommendation BreakTodo title': _T(
        'BreakTodo (iOS)',
        'BreakTodo（iOS）',
        'BreakTodo（iOS）'),
    'About recommendation BreakTodo desc': _T(
        'Add detail to a task by sending messages. Ask AI only for advice.',
        '用发消息的方式丰富任务信息。需要时再请 AI 给建议。',
        '用發訊息的方式豐富任務資訊。需要時再請 AI 給建議。'),
    'About recommendation App Store button': _T(
        'App Store',
        'App Store',
        'App Store'),
    'About recommendation Open button': _T(
        'Nowtiny',
        'Nowtiny',
        'Nowtiny',
        'Nowtiny'),
    'About MobileRead note': _T(
        'Note: each plugin button opens its Nowtiny page.',
        '注：每个插件按钮会打开对应的 Nowtiny 页面。',
        '註：每個外掛按鈕會開啟對應的 Nowtiny 頁面。',
        '註：每個外掛按鈕會開啟對應的 Nowtiny 頁面。'),
    'About recommendations site link': _T(
        'Explore more on <a href="{url}">Nowtiny</a>',
        '在 <a href="{url}">Nowtiny</a> 查看更多工具',
        '在 <a href="{url}">Nowtiny</a> 查看更多工具',
        '在 <a href="{url}">Nowtiny</a> 查看更多工具'),
    'About Xiaohongshu feedback link': _T(
        '',
        '问题反馈：<a href="{url}">小红书</a>',
        '',
        ''),
    'Please confirm the current book language is Chinese or Japanese Kanji.': _T(
        'Please confirm the current book language is Chinese or Japanese Kanji.',
        '请确认当前书籍语言为中文或日本汉字。',
        '請確認目前書籍語言為中文或日本漢字。'),
    'Language check': _T('Language check', '语言检查', '語言檢查'),
    'Continue': _T('Continue', '继续', '繼續'),
    'Book: {}\nLanguage: {}\nYou can still continue if this book contains Chinese or Japanese Kanji text.': _T(
        'Book: {}\nLanguage: {}\nYou can still continue if this book contains Chinese or Japanese Kanji text.',
        '书籍：{}\n语言：{}\n如果这本书包含中文或日本汉字内容，仍可继续处理。',
        '書籍：{}\n語言：{}\n如果這本書包含中文或日本漢字內容，仍可繼續處理。'),
    'The following {} book(s) are not marked as Chinese or Japanese:': _T(
        'The following {} book(s) are not marked as Chinese or Japanese:',
        '以下 {} 本书未标记为中文或日文：',
        '以下 {} 本書未標記為中文或日文：'),
    'The following {} book(s) are not marked as Chinese or Japanese and will be skipped:': _T(
        'The following {} book(s) are not marked as Chinese or Japanese and will be skipped:',
        '以下 {} 本书未标记为中文或日文，将被跳过：',
        '以下 {} 本書未標記為中文或日文，將被略過：'),
    'Some selected books are not marked as Chinese or Japanese.': _T(
        'Some selected books are not marked as Chinese or Japanese.',
        '部分所选书籍未标记为中文或日文。',
        '部分所選書籍未標記為中文或日文。'),
    'Skip listed books': _T('Skip listed books', '跳过列出的书籍', '略過列出的書籍'),
    'Skipped (language not Chinese/Japanese):': _T(
        'Skipped (language not Chinese/Japanese):',
        '已跳过（语言不是中文/日文）：',
        '已略過（語言不是中文/日文）：'),
    'All selected books were skipped by language check.': _T(
        'None of the selected books were converted, because their language is not Chinese or Japanese.',
        '所选书籍都没有转换，因为它们的语言不是中文或日文。',
        '所選書籍都沒有轉換，因為它們的語言不是中文或日文。'),
}

_finalize_message_catalog()


def normalize_ui_language(lang_index):
    if lang_index in _UI_LANGS:
        return lang_index
    return detect_calibre_ui_language()


def ui_language_combo_items():
    '''Native names. These stay put when the interface language changes.'''
    return [
        'English',
        '简体中文',
        '繁體中文（臺灣）',
        '繁體中文（香港）',
        '日本語',
        'Tiếng Việt',
    ]


def set_ui_language(lang_index):
    global _current_ui_lang
    _current_ui_lang = normalize_ui_language(lang_index)


def get_ui_language():
    return _current_ui_lang


def detect_calibre_ui_language():
    '''Map calibre GUI language to plugin UI language.'''
    try:
        from calibre.utils.localization import get_lang
        lang = (get_lang() or '').replace('-', '_').lower()
    except Exception:
        return UI_LANG_EN
    if lang in ('zh_cn', 'zh_sg', 'zh'):
        return UI_LANG_ZH_CN
    if lang in ('zh_hk', 'zh_mo'):
        return UI_LANG_ZH_HK
    if lang in ('zh_tw',):
        return UI_LANG_ZH_TW
    if lang == 'zh_hant':
        return UI_LANG_ZH_TW
    if lang.startswith('zh'):
        return UI_LANG_ZH_CN
    base = lang.split('_', 1)[0]
    if base == 'ja':
        return UI_LANG_JA
    if base == 'vi':
        return UI_LANG_VI
    return UI_LANG_EN


def apply_ui_language_from_prefs(prefs):
    lang = normalize_ui_language(prefs.get('ui_language', detect_calibre_ui_language()))
    set_ui_language(lang)


def translate(message, lang=None):
    '''Look up msgid in lang; omit lang (or pass None) to use the current UI language.'''
    entry = _MESSAGES.get(message)
    if entry is None:
        return message
    if lang not in _UI_LANGS:
        lang = _current_ui_lang
    return entry.get(lang, message)


def _(message):
    return translate(message)


def ngettext(singular, plural, n):
    '''Plugin-catalog plural strings (English / 简体 / 繁体 / 日本語 / Tiếng Việt).'''
    if n == 1:
        return _(singular)
    return _(plural)
