# -*- coding: utf-8 -*-

__license__ = 'GPL v3'

# English msgid -> Japanese UI string.
# Omitted msgids stay in English: Chinese sample glyphs, title-suffix markers,
# and names that are already the same in every language.

MESSAGES = {
    'Chinese Conversion': '簡繁変換',
    'Plugin catalog name': 'Chinese Conversion · 簡繁変換',
    'Plugin catalog description': (
        'OpenCC によるオフラインの電子書籍簡繁変換。任意で繁化姫のオンライン短文ツールも使えます。コミュニティ保守版。'),
    'Plugin catalog author': 'Sheldon（Hopkins1 のコミュニティフォーク）',
    'Plugin catalog released': '公開：2026年12月25日',
    'Plugin catalog calibre requirement': 'calibre 6.0.0 以降が必要です',
    'Plugin catalog platforms': '対応環境：linux、osx、windows',
    'Brand dialog tagline': 'オフラインの電子書籍簡繁変換。任意のオンライン短文ツール付き',
    'Chinese Punctuation': '中国語の句読点',
    'Interface Language:': '表示言語：',
    'Simplified Chinese': '簡体字中国語',
    'Traditional Chinese': '繁体字中国語',
    'Taiwan Chinese': '台湾向け',
    'Hong Kong Chinese': '香港向け',
    'Mainland China Chinese': '中国大陸向け',
    'Wiki Traditional Chinese': 'ウィキ繁体字',
    'Wiki Simplified Chinese': 'ウィキ簡体字',
    'ZhConvert mode Traditional': '繁体字中国語（汎用）',
    'ZhConvert mode Simplified': '簡体字中国語（汎用）',
    'ZhConvert mode Taiwan': '繁体字中国語（台湾）',
    'ZhConvert mode Hong Kong': '繁体字中国語（香港）',
    'ZhConvert mode Mainland': '簡体字中国語（中国大陸）',
    'ZhConvert mode Wiki Traditional': '繁体字中国語（ウィキ）',
    'ZhConvert mode Wiki Simplified': '簡体字中国語（ウィキ）',
    'ZhConvert online short-text conversion': '繁化姫オンライン短文変換',
    'Convert selected books': '選択した本を変換',
    'Minimal conversion': '最小設定で変換',
    'Minimal config': '最小設定',
    'Max config': '詳細設定',
    'Minimal conversion hint': '字体と文字方向だけを選びます。ほかの設定は詳しい設定と同じです。',
    'To Simplified': '簡体字にする',
    'To Traditional': '繁体字にする',
    'No changes': '変更しない',
    'OpenCC dictionaries': 'カスタム辞書',
    'Plugin version: {}': 'プラグインのバージョン：{}',
    'OpenCC dictionary version: {}': 'OpenCC 辞書：{}',
    'Rules updated {}': '規則の更新 {}',
    'OpenCC dictionary version with local: {0} + {1} files ({2})': (
        'OpenCC 辞書：{0} + ローカル（{1} ファイル：{2}）'),
    'OpenCC dictionary version with custom': (
        'OpenCC 辞書：{}。カスタムの変更を使っています'),
    'Local OpenCC dictionaries: {}': 'ローカルの OpenCC 辞書：{}',
    'OpenCC dictionaries intro': (
        'ここは同梱の OpenCC 辞書です。出典は OpenCC、保守は BYVoid です：https://github.com/BYVoid/OpenCC。編集して保存すると、変換は保存したローカルコピーを使います。# から始まる行は説明だけで、変換には使いません。'),
    'Plugin phrase list intro': (
        'ここはこのプラグインの補充語句です。開発者が保守し、このプラグインだけで使います。OpenCC がまだ持っていない簡体字から繁体字への語を補い、OpenCC とは互いに重ならない関係です。後の OpenCC 更新で同じ結果になる語は一覧から外すので、OpenCC が増えるほどこの一覧は短くなります。編集して保存すると、変換は保存したローカルコピーを使います。# から始まる行は説明だけで、変換には使いません。'),
    'Plugin simplified phrase list intro': (
        'ここはこのプラグインの簡体字向け補充語句です。開発者が保守し、このプラグインだけで使います。OpenCC がまだ持っていない繁体字から簡体字への語を補い、OpenCC とは互いに重ならない関係です。後の OpenCC 更新で同じ結果になる語は一覧から外すので、OpenCC が増えるほどこの一覧は短くなります。編集して保存すると、変換は保存したローカルコピーを使います。# から始まる行は説明だけで、変換には使いません。'),
    'Kept characters intro': (
        'ここは一覧にない限りそのまま残す文字です。開発者が保守し、このプラグインだけで使います。OpenCC 本来の辞書ではありません。ここにある文字は、一覧の語でない限りそのまま残ります。編集して保存すると、変換は保存したローカルコピーを使います。'),
    'Kept-character exceptions intro': (
        'ここはその文字をなお変換する語句です。開発者が保守し、このプラグインだけで使います。OpenCC 本来の辞書ではありません。この一覧の語はなお変換されます。例えば 模范 は 模範、干部 は 幹部、日光岩 は 日光巖 になります。編集して保存すると、変換は保存したローカルコピーを使います。'),
    'Dictionary tip': 'ヒント',
    'Dictionary tip hint': '選んでいる辞書の説明を表示します。',
    'Dictionary comment lines hint': (
        '灰色で # から始まる行は説明だけです。変換には使いません。行頭の # を消すとその行が有効になります。'),
    'UserPhrases.txt template': (
        '# UserPhrases.txt — カスタム辞書ファイル（最優先）\n'
        '#\n'
        '# 1行に1組。\n'
        '# 2つの語のあいだは Tab キーです。Space ではありません。\n'
        '# 元の語と変換後のあいだを空白にしても無効です。\n'
        '# 候補が複数のときだけ、変換後のあいだを空白にします：元の語<TAB>候補A 候補B\n'
        '#\n'
        '# 例（あいだは Tab であり、空白ではありません）：\n'
        '# 服务器\t伺服器\n'
        '#\n'
        '# 行頭の # を外すとその行が有効になります。\n'
        '# 「カスタムデータを削除」でこのファイルは空になります。\n'),
    '{} (bundled)': '{}（同梱）',
    '{} (local)': '{}（ローカル）',
    '{} (custom)': '{}（カスタム済み）',
    '{} (custom dictionary file)': '{}（カスタム辞書ファイル）',
    'Bundled OpenCC: {} ({})': '同梱の OpenCC 辞書：{}（{}）',
    'Built-in dictionaries: {}': '内蔵の辞書：{}',
    'Dictionary name custom phrases': '自分の語句',
    'Dictionary name plugin phrases': 'このプラグインの補充語句',
    'Dictionary name plugin simplified phrases': 'このプラグインの簡体字向け補充語句',
    'Dictionary name kept characters': '一覧にない限りそのまま残す文字',
    'Dictionary name kept-character exceptions': 'その文字をなお変換する語句',
    'Dictionary name s2t phrases': '簡体字から繁体字への語句',
    'Dictionary name regional phrases': '地域の言い回し',
    'Dictionary name s2t characters': '簡体字から繁体字への文字',
    'Dictionary name t2s phrases': '繁体字から簡体字への語句',
    'Dictionary name t2s characters': '繁体字から簡体字への文字',
    'Dictionary name t2s extra characters': '繁体字から簡体字への追加の文字',
    'Dictionary name Taiwan phrases': '台湾の言い回し',
    'Dictionary name Taiwan phrases reverse': '台湾の言い回し（逆方向）',
    'Dictionary name Taiwan variants': '台湾の字形',
    'Dictionary name Taiwan variant phrases': '台湾の字形の語句',
    'Dictionary name Taiwan variants reverse': '台湾の字形（逆方向）',
    'Dictionary name Taiwan variant phrases reverse': '台湾の字形の語句（逆方向）',
    'Dictionary name Hong Kong phrases': '香港の言い回し',
    'Dictionary name Hong Kong phrases reverse': '香港の言い回し（逆方向）',
    'Dictionary name Hong Kong variants': '香港の字形',
    'Dictionary name Hong Kong variant phrases': '香港の字形の語句',
    'Dictionary name Hong Kong variants reverse': '香港の字形（逆方向）',
    'Dictionary name Hong Kong variant phrases reverse': '香港の字形の語句（逆方向）',
    'Dictionary name Japanese characters': '日本の新字体',
    'Dictionary name Japanese phrases': '日本の新字体の語句',
    'Dictionary name Japanese characters reverse': '日本の新字体（逆方向）',
    'Dictionary name compatibility characters': '互換用の文字',
    'Dictionary header plugin phrases': (
        '# このプラグインの補充語句。開発者が保守し、このプラグインだけで使います。\n'
        '# この一覧は、OpenCC がまだ持っていない簡体字から繁体字への語を補います。\n'
        '# OpenCC とは互いに重なりません。OpenCC がまだ別の形に変える語だけを残します。\n'
        '# 後の OpenCC 更新で同じ結果になる語は外すので、OpenCC が増えるほどこの一覧は短くなります。\n'
        '# 例：英里 はそのまま、洋面 はそのまま、书云 は 書云 になります。\n'
        '# 自分の語句がこの一覧より優先されます。二つの語の間は Tab キーで、空白ではありません。\n'
        '# # で始まる行は説明で、変換には使いません。\n'),
    'Dictionary header plugin simplified phrases': (
        '# このプラグインの簡体字向け補充語句。開発者が保守し、このプラグインだけで使います。\n'
        '# この一覧は、OpenCC がまだ持っていない繁体字から簡体字への語を補います。\n'
        '# OpenCC とは互いに重なりません。OpenCC がまだ別の形に変える語だけを残します。\n'
        '# 後の OpenCC 更新で同じ結果になる語は外すので、OpenCC が増えるほどこの一覧は短くなります。\n'
        '# 欠けている字：牠 は 它、囓 は 啮、暱 は 昵、瞇 は 眯 になります。\n'
        '# 欠けている台湾の語：遊標 は 光标、行銷 は 营销 になります。\n'
        '# 助詞と分割：瞭 は 了、彷彿 は 仿佛、復甦 は 复苏、憑藉 は 凭借 になります。\n'
        '# 自分の語句がこの一覧より優先されます。二つの語の間は Tab キーで、空白ではありません。\n'
        '# # で始まる行は説明で、変換には使いません。\n'),
    'Dictionary header kept characters': (
        '# 一覧にない限りそのまま残す文字。開発者が保守し、このプラグインだけで使います。\n'
        '# OpenCC 本来の辞書ではありません。ここにある文字は、一覧の語でない限りそのまま残ります。\n'
        '# 対象の文字は 范、岳、征、干、岩 です。范仲淹、长征、长干行、岩田聪 のような書き方はそのままです。\n'
        '# なお変換する語は「その文字をなお変換する語句」にあります。自分の語句が優先されます。\n'
        '# # で始まる行は説明で、変換には使いません。\n'),
    'Dictionary header kept-character exceptions': (
        '# その文字をなお変換する語句。開発者が保守し、このプラグインだけで使います。\n'
        '# OpenCC 本来の辞書ではありません。范、岳、征、干、岩 はそのまま残り、この一覧の語だけが別の字形になります。\n'
        '# 例：模范 は 模範、干部 は 幹部、日光岩 は 日光巖 になります。\n'
        '# 自分の語句がこの一覧より優先されます。二つの語の間は Tab キーで、空白ではありません。\n'
        '# # で始まる行は説明で、変換には使いません。\n'),
    'Dictionary header OpenCC source': (
        '# この一覧の出典は OpenCC です。\n'
        '# 保守：BYVoid\n'
        '# リポジトリ：https://github.com/BYVoid/OpenCC\n'
        '# ライセンス：Apache-2.0\n'
        '# 編集して保存すると、変換は保存したローカルコピーを使います。\n'
        '# # で始まる行は説明で、変換には使いません。\n'),
    'Dictionary header OpenCC generated phrases': (
        '# この一覧の出典は OpenCC です。OpenCC が香港と台湾の語句一覧から生成します。\n'
        '# 保守：BYVoid\n'
        '# リポジトリ：https://github.com/BYVoid/OpenCC\n'
        '# ライセンス：Apache-2.0\n'
        '# 編集して保存すると、変換は保存したローカルコピーを使います。\n'
        '# # で始まる行は説明で、変換には使いません。\n'),
    'Dictionary header OpenCC compatibility characters': (
        '# この一覧の出典は OpenCC です。字形データは Unicode Consortium のものです。\n'
        '# Unicode データ：https://www.unicode.org/Public/UCD/latest/ucd/UnicodeData.txt\n'
        '# OpenCC の保守：BYVoid\n'
        '# OpenCC のリポジトリ：https://github.com/BYVoid/OpenCC\n'
        '# ライセンス：Apache-2.0\n'
        '# 編集して保存すると、変換は保存したローカルコピーを使います。\n'
        '# # で始まる行は説明で、変換には使いません。\n'),
    'Save local dictionary': 'カスタム辞書を保存',
    'Delete custom data': 'カスタムデータを削除',
    'Open dictionary folder': 'カスタム辞書のフォルダを開く',
    'Save changes to {}?': '「{}」への変更を保存しますか？',
    'Restore the bundled OpenCC file for {}? Local edits will be discarded.': (
        '「{}」のカスタム変更を削除しますか？変換は内蔵の辞書に戻ります。'),
    'Delete custom phrase data? The default instructions will be restored.': (
        'カスタム語句データを削除しますか？現在の言語の初期説明に戻ります。'),
    'Saved local dictionary: {}': '保存しました。変換では「{}」のカスタム内容を使います。',
    'Restored bundled dictionary: {}': (
        '「{}」のカスタム変更を削除し、内蔵の辞書に戻しました。'),
    'Custom data cleared. Default instructions restored.': (
        'カスタムデータを消去し、現在の言語の初期説明に戻しました。'),
    'Could not save the local dictionary.': 'この辞書を保存できませんでした。もう一度お試しください。',
    'This dictionary is already using the bundled file.': 'この辞書に削除できるカスタム変更はありません。',
    'Phrase direction s2t': '簡体字 → 繁体字（汎用）',
    'Phrase direction s2tw': '簡体字 → 台湾',
    'Phrase direction s2hk': '簡体字 → 香港',
    'Phrase direction t2s': '繁体字 → 簡体字',
    'Phrase direction tw2s': '台湾 → 簡体字',
    'Phrase direction hk2s': '香港 → 簡体字',
    'Phrase direction t2tw': '繁体字 → 台湾',
    'Phrase direction t2hk': '繁体字 → 香港',
    'Custom phrases intro': (
        'ここは自分の語句を追加する一覧です。変換ではこれらの語句が先に使われます。変換方向を選び、元の語句と変換後の語句を入れて、「追加」を押します。'),
    'Search custom phrases': '追加済みの語句を検索',
    'Search results': '検索結果',
    'Search all dictionaries': 'すべての辞書を検索',
    'Search all dictionaries hint': (
        '内蔵の一覧と自分の語句を含む、すべてのローカル辞書を検索します。一致した項目をすべて表示します。'),
    'Dictionary': '辞書',
    'Dictionary search hits: {}': '{} 件一致しました',
    'Dictionary search no hits': '一致する項目はありません。',
    'Dictionary search blank hint': (
        '文字または語句を入力すると、すべての辞書を検索します。Esc で検索欄から離れます。'),
    'Conversion direction': '変換方向',
    'Original phrase': '元の語句',
    'Target phrase': '変換後の語句',
    'Add phrase': '追加',
    'Clear search input': '入力をクリア',
    'Swap phrase sides': '入れ替え',
    'Swap phrase sides hint': '元の語句と変換後の語句を入れ替えます。',
    'Search add phrase hint': (
        '検索した語を入れました。方向が逆なら左右を入れ替えてから追加してください。'),
    'Update phrase': '更新',
    'Delete phrase': '削除',
    'This phrase is already added.': 'この語句はすでに追加されています。',
    'Enter both phrases.': '元の語句と変換後の語句を両方入力してください。',
    'Select a phrase to update.': '更新する語句を一覧から選んでください。',
    'Select a phrase to delete.': '削除する語句を一覧から選んでください。',
    'Clear custom phrases?': 'カスタム語句をすべて削除しますか？元に戻せません。',
    'No custom phrases to clear.': '削除できるカスタム語句はありません。',
    'Cleared custom phrases.': 'カスタム語句を削除しました。',
    'Conversion mode:': '変換モード：',
    'Convert to:': '変換先：',
    'Text to send:': '送信する文字：',
    'Text to convert:': '変換する文字：',
    'Converted result:': '変換結果：',
    'Clear': 'クリア',
    'Copy result': '結果をコピー',
    'Send for conversion': '送信して変換',
    'Convert': '変換',
    'ZhConvert input byte count': 'UTF-8 のサイズ：{count} / {limit} バイト',
    'ZhConvert short-text intro': '繁化姫で短い文章を変換：',
    'ZhConvert footer note': (
        '<a href="{url}">繁化姫</a>は優秀なオンライン変換ツールで、無料の変換 API もあります。このウィンドウはオフライン機能ではありません。'),
    'ZhConvert persistent privacy notice': (
        '任意のオンラインツールです。ここに入力した文字だけが第三者のサービスへ送られます。このプログラムは <a href="{url}">繁化姫 API</a> を使います。繁化姫の商用利用は有料です。電子書籍の変換はこれまでどおり完全にオフラインです。'),
    'Contacting ZhConvert…': '繁化姫に接続しています…',
    'ZhConvert result metadata': 'モード：{converter} · モジュール：{modules} · 辞書：{revision}',
    'ZhConvert result ready': '{mode} に変換しました。',
    'Enter text before sending.': '送信する文字を先に入力してください。',
    'The selected conversion mode is not supported.': '選んだ変換モードには対応していません。',
    'The text is too long for this short-text tool.': '文字が長すぎて、この短文ツールでは扱えません。',
    'ZhConvert is busy or rate-limiting requests. Please try again later.': (
        '繁化姫が混雑しているか、リクエストを制限しています。しばらくしてからもう一度試してください。'),
    'The ZhConvert request timed out.': '繁化姫へのリクエストがタイムアウトしました。',
    'Could not connect to ZhConvert. Check your network and try again.': (
        '繁化姫に接続できません。ネットワークを確認して、もう一度試してください。'),
    'ZhConvert returned an HTTP error.': '繁化姫が HTTP エラーを返しました。',
    'ZhConvert could not convert this text.': '繁化姫はこの文字を変換できませんでした。',
    'ZhConvert returned an invalid response.': '繁化姫が無効な応答を返しました。',
    'An unexpected error occurred during online conversion.': 'オンライン変換中に予期しないエラーが起きました。',
    'Traditional Chinese (Taiwan)': '繁体字中国語（台湾）',
    'Traditional Chinese (Hong Kong)': '繁体字中国語（香港）',
    'Update quotes: “ ”,‘ ’ -> 「 」,『 』': '引用符を更新：“ ”、‘ ’ → 「 」、『 』',
    'Update quotes: 「 」,『 』 -> “ ”,‘ ’': '引用符を更新：「 」、『 』 → “ ”、‘ ’',
    'Conversion Direction': '言語の変換方向を設定',
    'No Conversion': '変換しない',
    'Traditional to Simplified': '繁体字から簡体字',
    'Simplified to Traditional': '簡体字から繁体字',
    'Traditional to Traditional': '繁体字から繁体字',
    'Traditional to Traditional help': (
        '繁体字のまま、地域ごとの字形（中国大陸・香港・台湾）を調整します。香港と台湾の相互変換も含みます。'),
    'Script detect simplified': '簡体字中国語を検出しました。',
    'Script detect traditional': '繁体字中国語を検出しました。',
    'Writing mode detect vertical': '縦書きを検出しました。',
    'Writing mode detect horizontal': '横書きを検出しました。',
    'Language Styles': '言語スタイルを設定',
    'Input:': '入力：',
    'Output:': '出力：',
    'Mainland': '簡体字中国語（中国大陸）',
    'Hong Kong': '繁体字中国語（香港）',
    'Taiwan': '繁体字中国語（台湾）',
    'Japan': '日本',
    'Japanese Kanji': '日本の漢字',
    'Select the origin region of the input': '入力テキストの出身地域を選びます',
    'Select the desired region of the output': '出力テキストの目標地域を選びます',
    'Use output target phrases if possible': '目標地域の言い方に置き換える',
    'Use target region phrases help': (
        '語全体を目標地域の言い方に置き換えます。台湾向けでは「软件」が「軟體」に、「程序」が「程式」になります。'),
    'Check to allow region specific word replacements if available': (
        '使えるときは地域の慣用表現を置き換えます'),
    'Use Jieba segmentation (experimental)': '語に切ってから変換',
    'Use Jieba segmentation help': (
        '変換の前に語へ分割するので、「王后」のような語が途中で切れにくくなります。最初の実行は少し遅くなることがあります。'),
    'OpenCC segmentation mode: {0}': 'OpenCC の分割モード：{0}',
    'Segmentation: Jieba': '語に切ってから変換：Jieba',
    'Segmentation: OpenCC mmseg': '語に切ってから変換：OpenCC mmseg',
    'Jieba segmentation samples:': '分割の例：',
    'No Jieba segmentation samples recorded for this book.': 'この本には分割の例が記録されていません。',
    '----Log Jieba samples begin----': '----分割の例 開始----',
    '----Log Jieba samples end----': '----分割の例 終了----',
    'Use Jieba segmentation before OpenCC conversion (Default: False)': (
        'OpenCC の前に語へ分割（初期値：オン）'),
    'MediaWiki post-processing': 'ウィキペディアの地域語',
    'MediaWiki post-processing help': (
        '台湾・香港・中国大陸のウィキペディアで使われる地域語を補います。2字以上の語だけが変わります。地名は変わることがあり、たとえば「三藩市」が「舊金山」になります。'),
    'skipped; OpenCC keeps the characters': 'スキップしました。1字は OpenCC のままです',
    'Apply MediaWiki post-processing after OpenCC (Default: False)': (
        'OpenCC のあと MediaWiki 後処理を行う（初期値：オフ）'),
    'MediaWiki zhconv layer: {0}': 'MediaWiki zhconv 層：{0}',
    'MediaWiki zhconv layer unavailable; skipping': 'MediaWiki zhconv は使えません。スキップしました',
    'MediaWiki zhconv: on': 'MediaWiki 後処理：オン',
    'MediaWiki zhconv: off': 'MediaWiki 後処理：オフ',
    'Quotation Marks': '記号を設定',
    'Advanced options': '詳細オプション',
    'Output and fonts': '出力とフォント',
    'Bilingual annotation section': '対訳注',
    'Image text': '画像内の文字',
    'Example': '例',
    'Click example to switch option': '例をクリックするとオプションが切り替わります',
    'Click example to toggle option': '例をクリックするとこのオプションがオン／オフになります',
    'Text Direction:': '文字方向を設定：',
    'Horizontal': '左から右（横書き）',
    'Vertical': '上から下（縦書き）',
    'Horizontal (short)': '横書き',
    'Vertical (short)': '縦書き',
    'Keep original layout': '元の組版のままにする（横書き・縦書きは変えない）',
    'Select the desired text orientation': '左から右か、上から下かを選びます',
    'Update punctuation': '句読点を更新',
    'Quotation marks help': '目標の中国語の字形に合わせて引用符を切り替えます。',
    'Include metadata': 'メタデータを含める',
    'Include metadata help': '書名、著者、タグ、出版社、コメントも変換します。',
    'CJK font policy': '中国語フォントの方針',
    'CJK font policy keep': 'そのまま',
    'CJK font policy serif': '明朝体（Serif）にそろえる',
    'CJK font policy sans': 'ゴシック体（Sans）にそろえる',
    'Current fonts: {0}': '現在のフォント：「{0}」',
    'No specific fonts detected; the reader’s default fonts will be used.': (
        '特定のフォントはありません。リーダーの標準フォントを使います。'),
    'CJK font policy serif help': '本文を明朝体（Song／Ming）にそろえます。',
    'CJK font policy sans help': '本文をゴシック体（Hei）にそろえます。',
    'CJK embedded simplified font warning': (
        'この本は「{0}」を埋め込んでいます。繁体字の字形が足りないことがあります。そろえる方を選んでください。'),
    'CJK embedded font general warning': (
        'この本には埋め込みフォントがあります。そのままにすると、変換後の見た目が揃わないことがあります。'),
    'Add identifying suffix to generated book title': '新しい本の書名に識別用の接尾辞を付ける',
    'Suffix timestamp format': '接尾辞の時刻形式',
    'Suffix timestamp off': 'オフ',
    'Suffix timestamp iso': 'ISO 風（並べ替えやすい）',
    'Suffix timestamp compact': '短い形式',
    'Suffix timestamp no seconds': '秒なし',
    'Generated book suffix help': (
        '新しい書名の末尾に短い印（字形、地域、任意の時刻）を付けます。「オフ」にすると識別用の接尾辞は付きません。'),
    'Use conversion date for new book': '新しい本の日付を変換した日時にする',
    'Use conversion date for new book help': (
        '新しい本の日付は今日になるので、日付順で見つけられます。オフにすると元の本の日付を残します。'),
    'Generated book suffix example': '書名_{}_07-29_21-34',
    'Generated book suffix example off': '書名',
    'Generated book suffix example iso': '書名_{}_2026-08-06_14-23-09',
    'Generated book suffix example compact': '書名_{}_20260806_142309',
    'Generated book suffix example no seconds': '書名_{}_2026-08-06_14-23',
    'Store conversion info in Comments': '変換情報をコメントに書く',
    'Store conversion info in Comments help': '新しい本のコメントに、今回の変換の短い要約を追加します。',
    'Comments script tags: {}': '文字体系：{}',
    'Comments image count: {}': '画像：{}',
    'Comments embedded fonts: {}': '埋め込みフォント：{}',
    'Comments embedded fonts none': 'なし',
    'Comments ebook version: {}': '形式のバージョン：{}',
    'Create Chinese script column': '簡繁マークを追加',
    'Chinese script column title': '簡繁マーク',
    'Chinese script column purpose': (
        'タグのように、カンマ区切りの簡繁マーク列を追加します。calibre を再起動すると表示されます。簡体字の本には「简体中文」が付きます。'),
    'Chinese script column name': '簡繁',
    'Chinese script column description': (
        'タグのようにカンマで区切った簡繁マーク。簡体字の本には 简体中文 が付きます。'),
    'Chinese script mark no selection': '本を1冊選んでから、簡繁マークを追加してください。',
    'Chinese script mark not one book': (
        '簡繁マークは一度に1冊だけです。いま {count} 冊選択されています：{titles}。'),
    'Chinese script mark already': (
        '「{title}」にはすでに簡繁マークがあります：{marks}。'),
    'Chinese script mark added': '「{title}」に簡繁マークを追加しました：{marks}。',
    'Chinese script mark added restart': (
        '「{title}」に簡繁マークを追加しました：{marks}。ライブラリにこの列を出すには calibre を再起動してください。'),
    'Chinese script mark unknown script': (
        '「{title}」が簡体字か繁体字か判断できなかったので、マークは追加しませんでした。'),
    'Chinese script mark no format': (
        '「{title}」に EPUB も AZW3 もないので、簡繁マークは追加しませんでした。'),
    'Chinese script mark failed': '「{title}」に簡繁マークを追加できませんでした（{marks}）：{error}',
    'Chinese script mark not saved': 'マークは保存されませんでした',
    'Chinese script column exists': 'このライブラリにはすでに文字体系の列があります。',
    'Chinese script column created': (
        '文字体系の列を作りました。calibre を再起動してから、もう一度変換すると新しい本にマークが付きます。'),
    'Chinese script column renamed': (
        '列の見出しを「{}」に更新しました。一覧が古い名前のままなら calibre を再起動してください。'),
    'Chinese script column create failed: {}': '文字体系の列を作れませんでした：{}',
    'Chinese script column missing': (
        'このライブラリに簡繁列がありません。変換ダイアログでマークを追加し、calibre を再起動してください。'),
    'Chinese script column no library': '先に calibre のライブラリを開いてください。',
    'Bilingual annotation': '対訳注（原文を下に表示）',
    'Bilingual annotation help': '変換後を本行に、原文をその下に小さい字で表示します。',
    'Bilingual original mode': '対訳の原文モード',
    'Bilingual mode keep full original': '原文をすべて残す',
    'Bilingual mode keep changed characters': '変わった字だけ残す',
    'Bilingual mode full help': '2行目に原文全体を続けて表示します。',
    'Bilingual mode changed help': '2行目には変わった字だけを、間を空けて残します。',
    'Bilingual original mode: {0}': '対訳の原文モード：{0}',
    'Bilingual original mode: full or changed (Default: full)': (
        '対訳の原文モード：full（原文を残す）または changed（変わった字だけ）。初期値 full'),
    'Forced conversion (coverage first)': '強制変換（カバー優先）',
    'Forced conversion coverage help': (
        '簡体字と繁体字が混ざった文章をより広く変換します。対訳注が必要です。例：软體/软件 → 軟件'),
    'Forced pivot conversion: {0}': '簡体字を軸にした強制変換：{0}',
    'enabled': 'オン',
    'disabled': 'オフ',
    'Force coverage-first conversion through a Simplified pivot (requires --bilingual-annotation)': (
        '簡体字を軸に、カバー優先の変換を強制する（--bilingual-annotation が必要）'),
    '--force-pivot requires --direction s2t and --bilingual-annotation': (
        '--force-pivot には --direction s2t と --bilingual-annotation が必要です'),
    'Lighter output': '軽い出力',
    'Remove embedded font files': '埋め込みフォントを削除',
    'Remove embedded font files help': (
        '本に入っているフォントを外して、小さく速いファイルにします。リーダーはシステムのフォントを使います。'),
    'Remove image files from book': '本から画像ファイルを削除',
    'Remove image files from book help': (
        '挿絵と表紙を外し、ほぼ文字だけの本にして処理を速くします。'),
    'Remove leading spaces': '先頭の空白を削除',
    'Remove leading spaces help': (
        '段落の先頭の空白を外します。字下げに使われる中国語の空白2つも含みます。'),
    'Add paragraph gap': '段落のあいだに少し空きを足す',
    'Add paragraph gap help': (
        '先頭の空白を外すと、段落が詰まりすぎることがあります。オンにすると現在の間隔を確認します。段落の上下の余白がすでに 0 より大きければ変えません。何度変換しても空きは積み重なりません。空きがないときだけ、よく使う 0.8em の下余白を足します。'),
    'Vision OCR disabled because images removed': (
        'OCR には画像が必要です。「画像ファイルを削除」がオンのあいだは使えません。'),
    'Progress stage lighter output': 'フォント／画像を削除しています…',
    'Enable Vision OCR image enhancement': 'Vision OCR の画像強化を有効にする',
    'Vision OCR help': '画像内の中国語を読み取り、変換に含めます（対応しているシステムだけ）。',
    'Vision OCR unsupported': '画像の文字読み取りは使えません',
    'Vision OCR unsupported message': (
        '画像の中国語を読むには macOS 12 以降が必要です。この変換ではこの機能をオフにしました。'),
    'Vision OCR language notice': 'Vision OCR の言語について',
    'Vision OCR language notice summary': '優先する OCR 言語が、この macOS ではいま使えません。',
    'OCR language missing problem': '優先する OCR 言語（{}）がこのシステムにありません。',
    'OCR language missing suggestion': 'この変換では Vision OCR の強化をオフにすることをおすすめします。',
    'OCR language missing action': (
        'macOS の「システム設定 > 一般 > 言語と地域」で必要な言語パックを追加またはダウンロードしてから、OCR をやり直してください。'),
    'Vision OCR large job notice': '画像が多い OCR',
    'Vision OCR large job summary': '画像を {} 枚検出しました。OCR には時間がかかることがあります。この変換で OCR を実行しますか？',
    'Vision OCR large job details': '「OCR をスキップ」を選ぶと、ほかの変換設定はそのまま、この実行だけ OCR をオフにします。',
    'Run OCR': 'OCR を実行',
    'Skip OCR': 'OCR をスキップ',
    'OCR notice problem line': '問題：{}',
    'OCR notice suggestion line': '提案：{}',
    'OCR notice action line': '操作：{}',
    'OCR disabled preview': 'OCR はオフです。認識のプレビューはありません。',
    'OCR enabled but no preview': 'Vision OCR は実行しましたが、画像文字のサンプルはありません。',
    'OCR preview header': '最近の OCR サンプル（最新 3 件）：',
    'OCR preview item': '[{}] 画像：{}',
    'OCR preview recognized': '認識：{}',
    'OCR preview converted': '変換後：{}',
    'No OCR sample text': 'サンプル文字なし',
    'OCR summary line': 'OCR を実行：画像 {} 枚を認識し、文字結果 {} 件を作りました。例：{}',
    'OCR summary images line': '画像数：{}、名前（最大 3 件）：{}',
    'OCR enabled but not used summary': 'OCR はオンですが、この変換では使われませんでした（対象の画像文字がありません）。',
    'OCR enabled but no image resources summary': 'OCR はオンですが、この EPUB に画像リソースはありません。',
    'OCR enabled but no delta summary': 'OCR は実行しましたが、認識結果は既存の画像説明と同じなので、ファイルは変えていません。',
    'OCR executed with no content delta; creating a new copy for review.': (
        'OCR を実行しましたが内容の差はありません。確認用に新しいコピーを作ります。'),
    'Settings...': '設定…',
    'Entire eBook': '本全体',
    'Current File': '現在のファイル',
    'Tagged Text in Current File': '現在のファイル内のマークした文字',
    '“Tagged Text” is bracketed by <!--PI_SELTEXT_START--> and <!--PI_SELTEXT_END-->': (
        '「マークした文字」は <!--PI_SELTEXT_START--> と <!--PI_SELTEXT_END--> で囲まれています'),
    'Source': '変換範囲を設定',
    'Punctuation': '句読点',
    'Clear All': 'すべて解除',
    'Set All': 'すべて選択',
    'Default': '初期値',
    'Valid input/output combinations:\nNot Applicable': '有効な入力／出力の組み合わせ：\n該当なし',
    'Valid input/output combinations:\nHong Kong/Mainland\nMainland/Mainland\nTaiwan/Mainland\nMainland/Japanese Kanji': (
        '有効な入力／出力の組み合わせ：\n香港／中国大陸\n中国大陸／中国大陸\n台湾／中国大陸\n中国大陸／日本の漢字'),
    'Valid input/output combinations:\nMainland/Hong Kong\nMainland/Mainland\nMainland/Taiwan\nJapanese Kanji/Mainland': (
        '有効な入力／出力の組み合わせ：\n中国大陸／香港\n中国大陸／中国大陸\n中国大陸／台湾\n日本の漢字／中国大陸'),
    'Valid input/output combinations:\nHong Kong/Mainland\nMainland/Hong Kong\nTaiwan/Mainland\nMainland/Taiwan\nMainland/Mainland\nHong Kong/Hong Kong\nTaiwan/Taiwan\nHong Kong/Taiwan\nTaiwan/Hong Kong': (
        '有効な入力／出力の組み合わせ：\n香港／中国大陸\n中国大陸／香港\n台湾／中国大陸\n中国大陸／台湾\n中国大陸／中国大陸\n香港／香港\n台湾／台湾\n香港／台湾\n台湾／香港'),
    'Target phrases not available for Hong Kong ↔ Taiwan conversion. Only character variants are adjusted; regional wording is not swapped.': (
        '香港と台湾の相互変換では、地域の慣用表現は使えません。字形だけを調整し、言い方は入れ替えません。'),
    'Convert Chinese Text Simplified/Traditional': '簡繁変換',
    'No book open': '本が開いていません',
    'Need to have a book open first.': '先に本を開いてから変換してください。',
    'Before: Text Conversion': '変換前',
    'No Changes': '変更なし',
    'The output configuration selected is not supported.\n Please use a different Input/Output Language Styles combination': (
        'この言語の組み合わせは変換できません。別の変換方向を選んでください。'),
    'Failed': '失敗',
    'Failed to convert Chinese, click "Show details" for more info': (
        '中国語の変換に失敗しました。「詳細を表示」で詳しい情報を見てください'),
    'No text meeting your criteria was found to change.\nNo changes made.': (
        '変更が必要な内容はありませんでした。'),
    'Cannot Process': '処理できません',
    'No file open for editing or the current file is not an (x)html file.': (
        'エディタで HTML ファイルを開いてから変換してください。'),
    'Converting': '変換しています',
    'OK': 'OK',
    'Start Processing': '処理を開始',
    'Cancel': 'キャンセル',
    'Processing…': '処理中…',
    'Processing complete': '処理が完了しました',
    'OCR progress': 'OCR の進捗',
    'Processing progress': '処理の進捗',
    'OCR progress status': 'OCR の進捗：画像 {}/{}',
    'Progress stage starting': '開始しています…',
    'Progress stage metadata': 'メタデータを更新しています…',
    'Progress stage orientation': '文字方向を更新しています…',
    'Progress stage html': '本文を変換しています {}/{}',
    'Progress stage polish': 'スタイルを更新しています…',
    'Progress stage complete': 'この本の変換ステップが完了しました',
    'OCR completed status': '画像 {} 枚の OCR が完了しました',
    'Result preview': '結果のプレビュー',
    'New books will be added to the library; original files are not modified.': (
        'ライブラリに新しい本を追加します。元のファイルは変更しません。'),
    'Processing ({}/{}): {}': '処理中（{}/{}）：{}',
    'Current book progress label': '{}/{} 「{}」',
    'Preparing background conversion…': 'バックグラウンド変換の準備をしています…',
    'Background conversion is still running. You can reopen this window when processing completes.': (
        'バックグラウンド変換はまだ動いています。処理が終わるとこのウィンドウが再び表示されます。'),
    'Hide': '隠す',
    'Library conversion is already running.': 'ライブラリの変換が進行中です。終わるまで待ってから、もう一度お試しください。',
    'No changes for “{}”; no new book created.': '「{}」に使える変更はありません。新しい本は作りませんでした。',
    'Source: {}\nNew book: {}\nLibrary id: {}\nFormat: {}\nSuffix: {}': (
        '元の本：{}\n新しい本：{}\nライブラリ ID：{}\n形式：{}\n接尾辞：{}'),
    'Source: {}\nNew book: {}\nLibrary id: {}\nFormat: {}': (
        '元の本：{}\n新しい本：{}\nライブラリ ID：{}\n形式：{}'),
    'Saved file log line': '保存したファイル：{}、保存先：{}',
    'Saved file name: {}': '保存したファイル：{}',
    'Saved file path: {}': '保存先：{}',
    'Log conversion id: {}': '変換 ID：{}',
    'Log generated at (local time): {}': '作成時刻（ローカル時間）：{}',
    'Log suffix time hint': '接尾辞の末尾は時-分-秒（HH-MM-SS）です。プラグインのバージョンではありません。',
    'Converted by Chinese Conversion · 简繁转换(for calibre) plugin': (
        '「Chinese Conversion · 简繁変換(for calibre)」プラグインで変換'),
    'Plugin comments tagline': (
        '横書き／縦書きの変換と、繁体字・簡体字の相互変換に対応します。完全にオフラインで、大規模言語モデルは使いません。'),
    '----Log numbered marker----': '----（{}/{}）{}----',
    'Log phase header': '——（{}/{}）{}——',
    'Log phase prepare': '準備',
    'Log phase processing': '変換処理',
    'Log phase summary': '処理のまとめ',
    'Log book heading: {}': '「{}」',
    'Log label result': '結果',
    'Log label time': '時間',
    'Log label chars': '文字',
    'Log label replacements': '置換',
    'Log label steps': '処理',
    'Log label preview': 'プレビュー',
    'Log label diagnostics': 'メモ',
    'Log label segmentation': '分割',
    'Log label file': 'ファイル',
    'Log label mark': 'マーク',
    'Log book outcome created: {}': '新しい本「{}」',
    'Log book outcome unchanged': '元の本はそのまま。新しい本はありません',
    'Log book chars line: {} {}': '{:,} 読み取り · {:,} 変換',
    'Log replacement summary: {} {}': '{:,} 箇所 · {:,} 組',
    'Log replacement omitted: {}': '… ほか {} 組は省略',
    'Log diagnostic omitted: {}': '… ほか {} 件は省略',
    'Log sum new': '新規',
    'Log sum unchanged': 'そのまま',
    'Log sum failed': '失敗',
    'Log sum time': '時間',
    'Log sum read': '読み取り',
    'Log sum converted': '変換済み',
    'Log sum about': 'およそ',
    'Log wan characters: {}': '約 {} 万字',
    'Log raw characters: {}': '{:,} 字',
    'Log under one minute': '1分未満',
    'Log elapsed labeled: {}': '所要 {}',
    'Log summary rhythm: {} {}': '{0}、{1}',
    'Log chip images: {}': '画像を削除 {}',
    'Log chip fonts: {}': '埋め込みフォント {}',
    'Log chip leading spaces: {}': '先頭の空白 {}',
    'Log chip gap added': '段落の空きを追加',
    'Log chip gap kept': '段落の空きはすでにあった',
    'Log chip bilingual': '対訳',
    'Log chip quotation western': '西洋式の引用符',
    'Log chip quotation east asian': '東アジア式の引用符',
    'Log chip horizontal': '横書き',
    'Log chip vertical': '縦書き',
    'Log chip punctuation': '句読点',
    'Log chip serif': '明朝体',
    'Log chip sans': 'ゴシック体',
    'Log chip mediawiki': 'MediaWiki 後処理',
    'Log chip phrases': '慣用表現',
    'Log chip metadata': '書籍情報',
    'Log chip jieba': '分割',
    'Log chip ocr': '画像の文字',
    'Log chip suffix: {}': '接尾辞 {}',
    'Log book result divider': '「{}」の結果',
    '----Log book info----': '---- この本の処理情報 ----',
    '----Log applied steps----': '----今回の処理----',
    'Log removed leading spaces: {}': '本文の先頭の空白を {} 箇所削除しました。',
    'Log leading spaces none': '先頭の空白を確認しました。削除するものはありませんでした。',
    'Log paragraph gap added': '空きのなかった段落の下に 0.8em の余白を足しました。',
    'Log paragraph gap kept': '段落の間隔を確認しました。既存の余白がすでに 0 より大きかったので、足していません。',
    'Log removed embedded fonts: {}': '埋め込みフォントを {} 個削除しました。',
    'Log embedded fonts none': '埋め込みフォントを確認しました。削除するものはありませんでした。',
    'Log removed images: {}': '本から画像を {} 枚削除しました。',
    'Log images none': '画像を確認しました。削除するものはありませんでした。',
    'Log bilingual applied': '対訳の行を追加しました（変換後の下に原文）。',
    'Log quotation western': '引用符を西洋式にしました。',
    'Log quotation east asian': '引用符を東アジア式にしました。',
    'Log orientation horizontal': '文字方向を横書きにしました。',
    'Log orientation vertical': '文字方向を縦書きにしました。',
    'Log punctuation applied': '文字方向に合わせて句読点を調整しました。',
    'Log cjk font serif': '中国語フォントを明朝体にそろえました。',
    'Log cjk font sans': '中国語フォントをゴシック体にそろえました。',
    'Log mediawiki applied': 'OpenCC のあと、2字以上のウィキペディア地域語を置き換えました。',
    'Log target phrases applied': '目標地域の慣用表現を使いました。',
    'Log metadata applied': '書籍情報（書名、著者など）を変換しました。',
    'Log jieba applied': '変換の前に語へ分割しました。',
    'Log ocr applied': '画像内の中国語を読み取り、変換に含めました。',
    '----Log conversion stats----': '---- 変換の統計 ----',
    '----Log replacements----': '---- 置換の統計 ----',
    '----Log conversion diagnostics----': '---- 変換の診断 ----',
    '----Log preview----': '---- プレビュー ----',
    '----Log Jieba samples----': '---- 分割の例 ----',
    '----Log book info begin----': '----この本の処理情報 開始----',
    '----Log book info end----': '----この本の処理情報 終了----',
    '----Log preview begin----': '----プレビュー 開始----',
    '----Log preview end----': '----プレビュー 終了----',
    '----Log replacements begin----': '----置換の統計 開始----',
    '----Log replacements end----': '----置換の統計 終了----',
    '----Log conversion stats begin----': '----変換の統計 開始----',
    '----Log conversion stats end----': '----変換の統計 終了----',
    '----Log conversion diagnostics begin----': '----変換の診断 開始----',
    '----Log conversion diagnostics end----': '----変換の診断 終了----',
    'Conversion diagnostics: {} suspicious hits': '次の {} か所を確認してください：',
    'Conversion diagnostics': '変換結果の一部を確認してください',
    'Conversion completed with suspicious text that may need review.': (
        '変換が終わりました。いくつかの文字は、一度見ておくと安心です。'),
    '  Traditional-only input in Simplified mode: {}': '  簡体字へ変換するときに見つかった繁体字：{}',
    '  Ambiguous character fallbacks: {}': '  書き方が複数ある字：{}',
    '  Mixed input: {} (context: {})': '  簡繁が混ざった文字：{}（前後：{}）',
    '  Ambiguous fallback: {} → {}': '  1字に複数の形：{} → {}',
    '… and {} more samples not shown': '… ほか {} 件の例は表示していません',
    'Conversion stats total characters: {}': '文字数の合計：{}',
    'Conversion stats converted characters: {}': '変換した文字：{}',
    'Conversion stats replacement hits: {}': 'OpenCC の置換：{}',
    'Conversion stats process time: {}': '処理時間：{}',
    'Comments conversion info header': '変換情報',
    'Comments credit': '「簡繁変換」で変換',
    'Comments label direction': '方向',
    'Comments label when': '日時',
    'Comments label version': 'バージョン',
    'Comments conversion direction: {}': '変換方向：{}',
    'Comments direction trad to simp: {} → {}': '繁体字 → 簡体字（{} → {}）',
    'Comments direction simp to trad: {} → {}': '簡体字 → 繁体字（{} → {}）',
    'Comments direction trad to trad: {} → {}': '繁体字 → 繁体字（{} → {}）',
    'Progress elapsed': '経過 {}',
    'Progress eta': '残り約 {}',
    'Progress chars': '文字 {} / 変換済み {}',
    'Batch conversion stats summary': '一括の合計 — 時間 {}、文字 {}、変換済み {}',
    'OpenCC replacements: {} hits, {} unique pairs': 'OpenCC の置換：{} 箇所、異なる組 {}',
    '… and {} more unique pairs not shown': '… ほか {} 組は表示していません',
    'No OpenCC replacements recorded for this book.': 'この本には OpenCC の語の置換が記録されていません。',
    '----Log summary begin----': '----処理のまとめ 開始----',
    '----Log summary end----': '----処理のまとめ 終了----',
    'Preview length limit: {} characters': 'プレビューの上限：{} 字',
    'Preview truncated hint': 'プレビューは上の字数で切れています。',
    'Preview file header': 'ファイル：{}（先頭 {} 字）',
    'Preview file header full': 'ファイル：{}',
    'File: ': 'ファイル：',
    'Changed files: ': '変更したファイル：',
    'No text excerpt available.': '文字のプレビューはありません。',
    'Unknown': '不明',
    'No changes (originals kept):': '変更なし（元の本を保持）：',
    'Failed:': '失敗：',
    'Created 1 new book in the library:': 'ライブラリに新しい本を 1 冊作りました：',
    'Created {} new books in the library:': 'ライブラリに新しい本を {} 冊作りました：',
    'Failed: {}': '失敗：{}',
    'Conversion succeeded. The new book is already in your library. Open the library and check the most recently added book (sort by Date).': (
        '変換は成功し、新しい本はライブラリに入っています。ライブラリを開き、日付順でいちばん新しい本を確認してください。'),
    'Conversion succeeded. {} new books are already in your library. Open the library and check the most recently added entries (sort by Date).': (
        '変換は成功し、新しい本 {} 冊がライブラリに入っています。ライブラリを開き、日付順で新しい本を確認してください。'),
    'Changed Files': '変更したファイル',
    'See what changed': '変更を見る',
    'Close': '閉じる',
    'Plugin version: ': 'プラグインのバージョン：',
    'Configuration file: ': '設定ファイル：',
    'Output direction: ': '出力方向：',
    'No change': '変更しない',
    'No Change': '変更しない',
    'Traditional->Simplified': '繁体字→簡体字',
    'Simplified->Traditional': '簡体字→繁体字',
    'Traditional->Traditional': '繁体字→繁体字',
    'Input locale: ': '入力地域：',
    'Output locale: ': '出力地域：',
    'Use destination phrases: ': '目標の慣用表現を使う：',
    'Quotation Mark Style: ': '引用符のスタイル：',
    'Western': '西洋式',
    'East Asian': '東アジア式',
    'Text direction: ': '文字方向：',
    'Update punctuation to match text direction: ': '文字方向に合わせて句読点を更新：',
    'Output directory: Overwrite existing file': '出力先：既存のファイルを上書き',
    'Output directory: Same directory as input file': '出力先：入力ファイルと同じフォルダ',
    'Output directory: ': '出力先：',
    'Output file basename suffix: ': '出力ファイル名の接尾辞：',
    ' File(s) will be converted:': ' 件のファイルを変換します：',
    'Convert Chinese characters between traditional/simplified types and/or change text style.\nGenerally run as: calibre-debug --run-plugin "Chinese Conversion · 简繁转换" -- [options] ebook-filepath\nPlugin Version: ': (
        '繁体字と簡体字を変換し、文字のスタイルも変えられます。\n'
        '通常の実行：calibre-debug --run-plugin "Chinese Conversion · 简繁转换" -- [オプション] 電子書籍のパス\n'
        'プラグインのバージョン：'),
    'Set to the ebook origin locale if known (Default: cn)': '分かっていれば、電子書籍の出身地域を指定（初期値：cn）',
    'Set to the ebook target locale (Default: cn)': '電子書籍の目標地域を指定（初期値：cn）',
    'Set to the ebook conversion direction (Default: none)': '電子書籍の変換方向を指定（初期値：none）',
    'Convert phrases to target locale versions (Default: False)': '語句を目標地域の言い方にする（初期値：False）',
    'Keep original text with converted forms as bilingual annotations (Default: False)': (
        '変換後を本行にし、下に対訳注で原文を表示（初期値：False）'),
    'Bilingual annotation: ': '対訳注：',
    'Set to Western or East Asian (Default: no_change)': '西洋式または東アジア式の引用符（初期値：no_change）',
    'Set to the ebook origin locale if known (Default: no_change)': '文字方向を指定（初期値：no_change）',
    'Update punctuation to match direction change (Default: False)': '方向の変更に合わせて句読点を更新（初期値：False）',
    'Print out details as the conversion progresses (Default: False)': '変換の進み具合を詳しく表示（初期値：False）',
    'Run conversion operations without saving results (Default: False)': '変換はするが結果は保存しない（初期値：False）',
    'Do not print anything, ignore warnings - this option overrides the -s option (Default: False)': (
        '何も表示せず、警告を無視する（-s より優先。初期値：False）'),
    'Set to the ebook output file directory (Default: overwrite existing ebook file)': (
        '電子書籍の出力フォルダを指定（初期値：既存のファイルを上書き）'),
    'Append a suffix to the output file basename (Default: )': '出力ファイル名に接尾辞を付ける（初期値：なし）',
    'Force processing by ignoring warnings (e.g. allow overwriting files with no prompt)': (
        '警告を無視して処理する（確認なしで上書きするなど）'),
    'Show the settings based on user cmdline options and exit (Default: False)': (
        'コマンドラインのオプションから決めた設定を表示して終了（初期値：False）'),
    'One or more epub and/or azw3 ebook filepaths - UNIX style wildcards accepted': (
        'epub または azw3 のパスを1つ以上（UNIX のワイルドカード可）'),
    'Output directory not found': '出力フォルダが見つかりません',
    'Multiple output directory not found - only one allowed:': '出力フォルダが複数見つかりました。指定できるのは1つです：',
    'Output directory not a directory': '出力先がフォルダではありません',
    'Discarding - Not a file: ': '除外 — ファイルではありません：',
    'Discarding - Does not end in \'.epub\' or \'.azw3\': ': '除外 — 末尾が \'.epub\' でも \'.azw3\' でもありません：',
    'The input/output/direction combination selected is not supported.\n Please use a different input/output/direction combination': (
        '選んだ入力／出力／方向の組み合わせには対応していません。\n別の組み合わせを使ってください。'),
    'No hanzi conversion': '漢字は変換しません',
    'Using opencc-python conversion configuration file: ': 'opencc-python の変換設定ファイルを使用：',
    'No output directory specified, original ebook file will be overwritten. Is this OK? [N] or Y: ': (
        '出力フォルダが未指定です。元の電子書籍を上書きします。よろしいですか？ [N] または Y：'),
    'Exiting without changes': '変更せずに終了します',
    'No ebook files specified!': '電子書籍ファイルが指定されていません。',
    'Converting ebook: ': '電子書籍を変換しています：',
    'Changed': '変更済み',
    'Unchanged - No file written': '変更なし — ファイルは書いていません',
    '   Overwriting file with changes: ': '   変更でファイルを上書きしています：',
    '   --- TEST MODE - No Changes Written': '   --- テストモード — 変更は書いていません',
    '   Saving file to: ': '   保存先：',
    'No library open': 'ライブラリが開いていません',
    'Open a calibre library first.': '先に calibre のライブラリを開いてください。',
    'No books selected': '本が選択されていません',
    'Select one or more books in the library, then run Chinese Conversion.': (
        'ライブラリで本を1冊以上選び、簡繁変換を実行してください。'),
    'No conversion options were selected.': '変換の項目を少なくとも1つ選んでから、もう一度お試しください。',
    'Skipped (no EPUB/AZW3):': 'スキップ（EPUB/AZW3 なし）：',
    'Conversion complete': '変換完了',
    'Converted text in one book:': '1冊の文字を変換しました：',
    'Converted text in {} books:': '{} 冊の文字を変換しました：',
    'Failed to convert one or more books, click "Show details" for more info': (
        '1冊以上の変換に失敗しました。「詳細を表示」で詳しい情報を見てください'),
    'Convert traditional/simplified Chinese in selected books': '選択した本の簡繁中国語を変換',
    'None of the selected books have an EPUB or AZW3 format.': '選択した本に EPUB も AZW3 もありません。',
    'About': 'このプラグインについて',
    "What's new": '新バージョンの説明 ↗',
    'Check for updates': '新バージョンの機能 ↗',
    'Open release notes confirm': 'ブラウザで Nowtiny のページを開き、このプラグインの新バージョン説明を見ます。',
    'Open in browser': 'ブラウザで開く ↗',
    'About Chinese Conversion · 简繁转换': 'Chinese Conversion · 簡繁変換 について',
    'Version {}': 'バージョン {}',
    'Version: {}': 'バージョン：{}',
    'About latest update': '最新の更新（{date}）：{note}',
    'About whats new': (
        '変換用の辞書を更新しました。'),
    'Plugin description': (
        'LLM を使わない、オフラインの簡繁変換です。対訳表示、画像の削除、段落先頭の空白の削除、埋め込みフォントの削除、すべての字を変換するモードもあります。簡単で無料で使いやすい電子書籍の簡繁変換を目指しています。いまは EPUB がいちばん安定します。'),
    'About MobileRead link': '<a href="{url}">MobileRead の公開スレッド</a>',
    'About recent updates link': '<a href="{url}">最近の更新</a>',
    'About last updated': '最終更新：{}',
    'About welcome first run': (
        'はじめに：\n'
        '1. メインツールバーに簡繁変換を追加します（設定 → ツールバーとメニュー）。\n'
        '2. ライブラリで EPUB/AZW3 の本を1冊以上選びます。\n'
        '3. ボタンを押し、オプションを選んで「処理を開始」します。\n'
        '4. 終わったらライブラリの新しい本を開きます（元の本はそのままです）。'),
    'About offline highlight': (
        '電子書籍の変換は OpenCC で完全にオフラインです。任意の繁化姫の短文ウィンドウだけが、入力した文字をオンラインへ送ります。'),
    'About features': '主な機能',
    'About features list': (
        '• 繁体字 ↔ 簡体字、および地域の繁体字の言い方（中国大陸 / 香港 / 台湾）\n'
        '• 香港 ↔ 台湾の繁体字変換。対応しているところでは香港・台湾の慣用表現\n'
        '• 引用符、左から右 / 上から下の組版、句読点\n'
        '• ライブラリの EPUB/AZW3 をまとめて変換。新しい本を追加し、元の本は変えません\n'
        '• 任意の繁化姫オンラインウィンドウは、手入力の短文だけを扱います（本は読みません）\n'
        '• ライブラリ変換のログに、文字数、処理時間、OpenCC の置換統計を表示\n'
        '• 任意で変換の要約をコメントへ保存。OpenCC ver.1.4.3-dev の辞書。表示言語：English、簡体字、繁体字（台湾 / 香港）、日本語、Tiếng Việt'),
    'About quick start': 'はじめに',
    'About quick start steps': (
        '1. calibre の「設定 → ツールバーとメニュー」で、このプラグインをメインツールバーに追加します。\n'
        '2. ライブラリで本を1冊以上選びます（EPUB または AZW3）。\n'
        '3. 簡繁変換をクリックし、オプションを選んで「処理を開始」します。\n'
        '4. 終わったらライブラリの新しいコピーを見ます（元の本はそのままです）。'),
    'About lineage': (
        'Hopkins の calibre 用 Chinese Text Conversion プラグインから開発しています。\n'
        'このコミュニティフォーク（モジュール：chinese_text_conversion）はライブラリのツールバーから起動します。元の版は本の編集画面のプラグインメニューから起動していました（モジュール：chinese_text）。\n'
        'https://github.com/Hopkins1/TradSimpChinese'),
    'About release': '公開',
    'About release body': (
        '公開スレッド：\n'
        'https://www.mobileread.com/forums/showthread.php?t=373788\n'
        'カタログ：公式の calibre プラグインカタログにはまだ載っていません。'),
    'About maintainer': '保守',
    'About maintainer body': (
        'Sheldon（Hopkins1 のコミュニティフォーク）。\n'
        'Ask AI Plugin も保守しています — https://www.mobileread.com/forums/showthread.php?p=4547202#post4547202'),
    'About maintenance goals': '保守の目標',
    'About maintenance goals list': (
        '• 使いやすくする\n'
        '• 元の本を変えず、ライブラリに新しい本を追加して変換する\n'
        '• 見つけにくい編集画面専用の入口ではなく、ライブラリのツールバーから使う'),
    'Got it': '了解',
    'About recommendations heading': 'Nowtiny の calibre プラグイン',
    'About recommendation Markdown title': 'Markdown（for calibre）',
    'About recommendation Markdown desc': '本を Markdown のテキストにしてフォルダへ書き出します。',
    'About recommendation Ask AI title': 'Ask AI Plugin（for calibre）',
    'About recommendation Ask AI desc': '電子書籍を読み、管理しながら AI に質問します。',
    'About recommendation Simple Goal title': 'Simple Goal（for calibre）',
    'About recommendation Simple Goal desc': 'いま読んでいる本の短い一覧です。読了にするか進捗を同期し、全体の合計を見ます。',
    'About recommendation Booktoast title': 'Booktoast（for calibre）',
    'About recommendation Booktoast desc': 'calibre を開くと、過去のハイライトをランダムに表示します。',
    'About recommendation Ebbinghaus title': 'Ebbinghaus（for calibre）',
    'About recommendation Ebbinghaus desc': 'エビングハウスの忘却曲線で、ハイライトした文を覚えます。',
    'About recommendation No Updates title': 'No Update（for calibre）',
    'About recommendation No Updates desc': 'calibre の新バージョン通知をワンクリックで止めます。プラグインの更新通知はそのままです。',
    'About recommendation Pagelook title': 'Pagelook（for calibre）',
    'About recommendation Pagelook desc': '行間をすぐに設定します。calibre のビューアを Apple Books のような組版にします。',
    'About also from Nowtiny': 'Nowtiny のほかのツール',
    'About recommendation iOS title': 'Trad&Simp 簡繁変換（iOS）',
    'About recommendation iOS desc': '繁体字と簡体字のオフライン電子書籍アプリ。対訳で照合できます',
    'About recommendation LoveLetter title': 'LoveLetter（iOS）',
    'About recommendation LoveLetter desc': 'AI の文通相手に手紙を書く',
    'About recommendation Sticker Cal title': 'Sticker Cal（iOS）',
    'About recommendation Sticker Cal desc': 'ステッカーのカレンダー。写真が自動でステッカーになります',
    'About recommendation Sillycard title': 'Sillycard on Phone（iOS）',
    'About recommendation Sillycard desc': 'Silly Tavern のキャラクターカードを整理し、編集するアプリ',
    'About recommendation Churchill Cards title': 'Churchill Cards（iOS）',
    'About recommendation Churchill Cards desc': 'Churchill Solitaire 風の iPhone カードゲーム',
    'About recommendation What is this called title': 'What is this called?（iOS）',
    'About recommendation What is this called desc': '言葉当てゲームを記録するツール',
    'About recommendation BreakTodo title': 'BreakTodo（iOS）',
    'About recommendation BreakTodo desc': 'メッセージを送ってタスクの詳細を足します。AI には助言だけを頼みます。',
    'About MobileRead note': '注：各プラグインのボタンは、その Nowtiny ページを開きます。',
    'About recommendations site link': '<a href="{url}">Nowtiny</a> でほかのツールを見る',
    'Please confirm the current book language is Chinese or Japanese Kanji.': (
        'この本の言語が中国語か日本の漢字か確認してください。'),
    'Language check': '言語の確認',
    'Continue': '続ける',
    'Book: {}\nLanguage: {}\nYou can still continue if this book contains Chinese or Japanese Kanji text.': (
        '本：{}\n言語：{}\n中国語か日本の漢字が含まれていれば、このまま続けられます。'),
    'The following {} book(s) are not marked as Chinese or Japanese:': (
        '次の {} 冊は中国語または日本語としてマークされていません：'),
    'The following {} book(s) are not marked as Chinese or Japanese and will be skipped:': (
        '次の {} 冊は中国語または日本語としてマークされていないので、スキップします：'),
    'Some selected books are not marked as Chinese or Japanese.': (
        '選択した本の一部は中国語または日本語としてマークされていません。'),
    'Skip listed books': '一覧の本をスキップ',
    'Skipped (language not Chinese/Japanese):': 'スキップ（中国語／日本語ではない）：',
    'All selected books were skipped by language check.': (
        '選んだ本はどれも変換しませんでした。言語が中国語でも日本語でもないためです。'),
}
