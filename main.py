# -*- coding: utf-8 -*-

__license__ = 'GPL 3'
__copyright__ = '2022, Hopkins'

import re, os.path
from html.parser import HTMLParser
from html.entities import name2codepoint

try:
    from qt.core import (Qt, QAction, QDialog, QApplication, QCursor)
except ImportError:
    from PyQt5.Qt import (Qt, QAction, QDialog, QApplication, QCursor)


from calibre.gui2.tweak_book.plugin import Tool
from calibre.gui2.tweak_book import editor_name
from calibre_plugins.chinese_text_conversion.notices import (
    ask_confirm, show_notice, show_problem)
from calibre.ebooks.oeb.polish.container import OEB_DOCS, OEB_STYLES, get_container
try:
    from calibre.ebooks.oeb.polish.toc import get_toc, find_existing_ncx_toc, commit_toc
except:
    from calibre.ebooks.oeb.polish.toc import get_toc, find_existing_toc, commit_toc

from calibre_plugins.chinese_text_conversion.__init__ import (PLUGIN_NAME, PLUGIN_SAFE_NAME)
from calibre_plugins.chinese_text_conversion.i18n import _, apply_ui_language_from_prefs, detect_calibre_ui_language
from calibre_plugins.chinese_text_conversion.resources.opencc_python.opencc import OpenCC
from calibre_plugins.chinese_text_conversion.resources.bilingual import (
    BILINGUAL_STYLE_MARKER, BILINGUAL_STYLE_CSS, BILINGUAL_STYLE_BLOCK,
    BILINGUAL_BI_STYLE_CSS_TEXT, BILINGUAL_MAIN_STYLE_CSS_TEXT,
    BILINGUAL_RT_STYLE_CSS_TEXT, BILINGUAL_PAIR_STYLE_CSS_TEXT,
    BILINGUAL_PAIR_MAIN_STYLE_CSS_TEXT, BILINGUAL_PAIR_RT_STYLE_CSS_TEXT,
    BILINGUAL_MODE_FULL, align_conversion_segments,
    format_bilingual_html, normalize_bilingual_mode, strip_bilingual_annotations,
)
from calibre_plugins.chinese_text_conversion.resources.body_class import (
    append_calibre_chinese_text_class,
)
from calibre_plugins.chinese_text_conversion.resources.cjk_fonts import (
    CJK_FONT_POLICY_KEEP, CJK_FONT_STYLE_MARKER, apply_cjk_font_policy,
    cjk_font_style_block, normalize_cjk_font_policy, strip_cjk_font_style_blocks,
)
from calibre_plugins.chinese_text_conversion.ocr_compat import (
    is_vision_ocr_supported, enrich_images_with_ocr,
    get_preferred_ocr_languages, get_missing_ocr_language_notice,
    format_ocr_language_notice_message,
)
from calibre_plugins.chinese_text_conversion.library_flow import (
    SUFFIX_TIMESTAMP_DEFAULT, SUFFIX_TIMESTAMP_OFF,
    normalize_suffix_timestamp_format, suffix_timestamp_enabled,
)

'''
TradSimpChinese
This Calibre plugin converts the Chinese text characters in an ebook. It can
convert texts using traditional characters in a text containing simplified
characters. It also can convert texts using simplified characters in a text
containing traditional characters.

NOTE:
This code is based on the Calibre plugin Diap's Editing Toolbag

SEE ALSO:
https://en.wikipedia.org/wiki/Simplified_Chinese_characters
https://en.wikipedia.org/wiki/Traditional_Chinese_characters
https://en.wikipedia.org/wiki/Debate_on_traditional_and_simplified_Chinese_characters

'''


CONFIG_FILE = 'config'
DICT_FILE = 'dictionary'


# Default punctuation characters that are not enabled. Used to set the values for default button in
# the punctuation dialog. Vertical presentation forms of these are not generally used in vertical text.
# List was derived by examining actual vertical text epub books.
PUNC_OMITS = "。、；：！？…‥＿﹏，"


# Index into criteria      criteria values

INPUT_SOURCE = 0           # 0=whole book, 1=current file, 2=selected text
CONVERSION_TYPE = 1        # 0=No change, 1=trad->simp, 2=simp->trad, 3=trad->trad
INPUT_LOCALE = 2           # 0=Mainland, 1=Hong Kong, 2=Taiwan 3=Japan
OUTPUT_LOCALE = 3          # 0=Mainland, 1=Hong Kong, 2=Taiwan 3=Japan
USE_TARGET_PHRASES = 4     # True/False
QUOTATION_TYPE = 5         # 0=No change, 1=Western, 2=East Asian
OUTPUT_ORIENTATION = 6     # 0=No change, 1=Horizontal, 2=Vertical
UPDATE_PUNCTUATION = 7     # True/False
PUNC_DICT = 8              # punctuation swapping dictionary based on settings, may be None
PUNC_REGEX = 9             # precompiled regex expression to swap punctuation, may be None
ENABLE_VISION_OCR = 10     # True/False
INCLUDE_METADATA = 11      # True/False — convert OPF + Calibre library metadata
BILINGUAL_ANNOTATION = 12  # True/False — converted primary + original on smaller line below
USE_JIEBA_SEGMENTATION = 13  # True/False — optional Jieba before OpenCC conversion
FORCE_PIVOT_CONVERSION = 14  # True/False — lossy T->S->target normalization
APPEND_CONVERSION_SUFFIX = 15  # True/False — identify generated library books
CJK_FONT_POLICY = 16  # 'keep' | 'serif' | 'sans' — unify body CJK font stack
BILINGUAL_ANNOTATION_MODE = 17  # 'full' | 'changed' — bilingual original line mode
STORE_CONVERSION_INFO_IN_COMMENTS = 18  # True/False — write conversion stats into Comments
REMOVE_EMBEDDED_FONTS = 19  # True/False — drop embedded font files for lighter books
REMOVE_IMAGE_FILES = 20  # True/False — drop image files for pure-text / faster processing
SUFFIX_TIMESTAMP_FORMAT = 21  # 'off' | 'iso' | 'compact' | 'no_seconds'
USE_MEDIAWIKI_ZHCONV = 22  # True/False — optional MediaWiki zhconv after OpenCC
USE_CONVERSION_DATE = 23  # True/False — new book Date follows conversion time
REMOVE_LEADING_SPACES = 24  # True/False — drop indent spaces at the start of a paragraph
ADD_PARAGRAPH_GAP = 25  # True/False — add 0.8em below paragraphs that have no vertical margin
_LAST_OCR_PREVIEW_SAMPLES = []
_LAST_OCR_SUMMARY_STATS = None

#<!--PI_SELTEXT_START-->
seltext_start_tag = "PI_SELTEXT_START"

#<!--PI_SELTEXT_END-->
seltext_end_tag   = "PI_SELTEXT_END"

# Horizontal full width characters to their vertical presentation forms lookup before punctuation dialog
# modification
_h2v_master_dict = {'。':'︒', '、':'︑', '；':'︔', '：':'︓', '！':'︕', '？':'︖', '「':'﹁', '」':'﹂', '〈':'︿', '〉':'﹀',
        '『':'﹃', '』':'﹄', '《':'︽', '》':'︾', '【':'︻', '（':'︵', '】':'︼', '）':'︶','〖': '︗', '〗':'︘',
        '〔':'︹', '｛':'︷', '〕':'︺', '｝':'︸', '［':'﹇', '］':'﹈', '…':'︙', '‥':'︰', '—':'︱', '＿':'︳',
        '﹏':'︴', '，':'︐'}


# Calibre function passed into converter for getting resource files
def get_resource_file(file_type, file_name):
    if file_type == CONFIG_FILE:
        return get_resources('resources/opencc_python/config/' + file_name)
    elif file_type == DICT_FILE:
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            USER_PHRASES_FILE, read_user_dict_bytes, read_user_phrases_opencc_bytes,
            user_phrases_json_exists)
        if file_name == USER_PHRASES_FILE:
            conversion = getattr(get_resource_file, 'conversion', None)
            data = read_user_phrases_opencc_bytes(conversion)
            if data:
                return data
            if user_phrases_json_exists():
                return None
        user_bytes = read_user_dict_bytes(file_name)
        if user_bytes is not None:
            return user_bytes
        if file_name == USER_PHRASES_FILE:
            return None
        return get_resources('resources/opencc_python/dictionary/' + file_name)
    else:
        raise ValueError('conversion value incorrect')


def _set_resource_conversion(conversion):
    get_resource_file.conversion = conversion


get_resource_file.set_conversion = _set_resource_conversion
get_resource_file.conversion = None


# regular expression to remove ruby text
# newstring = oldstring.replace(/<rb>([^<]*)<\/rb>|<rp>[^<]*<\/rp>|<rt>[^<]*<\/rt>|<\/?ruby>/g, "$1");

# Spaces used as a first-line indent. U+3000 is the Chinese ideographic space.
_LEADING_INDENT_CHARS = (
    ' \t\r\n\f\v'
    '\u00a0\u3000'
    '\u2000\u2001\u2002\u2003\u2004\u2005\u2006\u2007\u2008\u2009\u200a'
    '\u202f\u205f\ufeff'
)
_LEADING_SPACE_ENTITIES = frozenset((
    'nbsp', 'ensp', 'emsp', 'emsp13', 'emsp14', 'numsp', 'puncsp',
    'thinsp', 'hairsp', 'zerowidthspace',
))
_PARAGRAPH_START_TAGS = frozenset((
    'p', 'div', 'li', 'blockquote', 'dd', 'dt', 'figcaption', 'caption',
    'td', 'th', 'section', 'article', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
    'br',
))
_PRESERVE_SPACE_TAGS = frozenset(('pre', 'code', 'textarea', 'script', 'style'))


class HTML_TextProcessor(HTMLParser):
    """
    This class takes in HTML files as a string.

    Conversion inventory (intentional):
    - OpenCC / quotes / vertical punctuation: visible text nodes only.
    - Skipped entirely: <style>, <script> (CSS/JS/JSON-LD identifiers).
    - Attributes: only rewrite lang="zh..." (not id/class/href/src/style=).
    - Comments, processing instructions, doctype: preserved as-is.
    - External CSS (OEB_STYLES): not run through this parser.
    - Optional CJK font policy: may inject #ctc-cjk-font-style and body.calibre-chinese_text.
    """

    def __init__(self, textConvertor = None):
          super().__init__(convert_charrefs=False)
          self.recording = 0
          self.result = []
          self.textConverter = textConvertor
          self.criteria = None
          self.converting = True
          self.language = None
          self._bilingual_style_injected = False
          self._cjk_font_style_injected = False
          self._in_style = False
          self._in_script = False
          self._preserve_space_depth = 0
          self._at_paragraph_start = False
          self.leading_space_hits = 0

          # Create regular expressions to modify quote styles
          self.trad_to_simp_quotes = {'「':'“', '」':'”', '『':'‘', '』':'’'}
          self.trad_to_simp_re = re.compile('|'.join(map(re.escape, self.trad_to_simp_quotes)))

          self.simp_to_trad_quotes = {'“':'「', '”':'」', '‘':'『', '’':'』'}
          self.simp_to_trad_re = re.compile('|'.join(map(re.escape, self.simp_to_trad_quotes)))

          # Create regular expression to look for common transliterated Chinese lang attributes
          self.zh_non_re = re.compile(r'lang=\"zh-Latn|lang=\"zh-Cyrl|lang=\"zh-Bopo|lang=\"zh-Mong', re.IGNORECASE)

          # Create regular expression to modify lang attribute
          self.zh_re = re.compile(r'lang=\"zh-[\-\w+]+\"|lang=\"zh\"', re.IGNORECASE)


    # Use this if one wants to reset the converter
    def setTextConvertor(self, textConvertor):
        self.textConverter = textConvertor

    def setLanguageAttribute(self, language):
        self.language = language

    def replace_quotations(self, data):
        # update quotes if desired
        if self.criteria[QUOTATION_TYPE] == 1:
            # traditional to simplified
            htmlstr_corrected = self.trad_to_simp_re.sub(lambda match: self.trad_to_simp_quotes[match.group(0)], data)
        elif self.criteria[QUOTATION_TYPE] == 2:
            # simplified to traditional
            htmlstr_corrected = self.simp_to_trad_re.sub(lambda match: self.simp_to_trad_quotes[match.group(0)], data)
        else:
            # no quote changes desired
            htmlstr_corrected = data
        return htmlstr_corrected


    # multiple_replace copied from ActiveState http://code.activestate.com/recipes/81330-single-pass-multiple-replace/
    # Copyright 2001 Xavier Defrang
    # PSF (Python Software Foundation) license (GPL Compatible)
    # https://docs.python.org/3/license.html
    def multiple_replace(self, replace_regex, replace_dict, text):
      # For each match, look-up corresponding value in dictionary
      return replace_regex.sub(lambda mo: replace_dict[mo.string[mo.start():mo.end()]], text)

    def processText(self, data, criteria):
##        print("processText:", data)
##        print('processText Criteria: ', criteria)

        self.criteria = criteria
        self.result.clear()
        self.reset()
        self._bilingual_style_injected = False
        self._cjk_font_style_injected = False
        self._in_style = False
        self._in_script = False
        self._preserve_space_depth = 0
        self._at_paragraph_start = False
        # Re-conversion safety: clear prior bilingual markup/style from already-converted books.
        if 'ctc-bi' in data or BILINGUAL_STYLE_MARKER in data:
            data = strip_bilingual_annotations(data)
        if CJK_FONT_STYLE_MARKER in data:
            data = strip_cjk_font_style_blocks(data)
        if self.criteria[INPUT_SOURCE] == 2:
            # turn off converting until a start comment seen
            self.converting = False
        else:
            self.converting = True

##        print("Feeding in text")
        self.feed(data)
        self.close()
        # return result
        return "".join(self.result)

    def _bilingual_enabled(self):
        return bool(
            self.criteria is not None
            and self.criteria[CONVERSION_TYPE] != 0
            and self.criteria[BILINGUAL_ANNOTATION])

    def _bilingual_mode(self):
        if self.criteria is None or len(self.criteria) <= BILINGUAL_ANNOTATION_MODE:
            return BILINGUAL_MODE_FULL
        return normalize_bilingual_mode(self.criteria[BILINGUAL_ANNOTATION_MODE])

    def _cjk_font_policy(self):
        if self.criteria is None or len(self.criteria) <= CJK_FONT_POLICY:
            return CJK_FONT_POLICY_KEEP
        return normalize_cjk_font_policy(self.criteria[CJK_FONT_POLICY])

    def _cjk_font_unify_enabled(self):
        return self._cjk_font_policy() != CJK_FONT_POLICY_KEEP

    def _remove_leading_spaces(self):
        criteria = self.criteria
        return bool(
            criteria is not None
            and len(criteria) > REMOVE_LEADING_SPACES
            and criteria[REMOVE_LEADING_SPACES])

    def _leading_indent_active(self):
        return (
            self._remove_leading_spaces()
            and self._at_paragraph_start
            and self.converting
            and self._preserve_space_depth == 0
            and not self._in_style
            and not self._in_script)

    def _consume_leading_indent(self, text):
        if not self._leading_indent_active():
            return text
        stripped = text.lstrip(_LEADING_INDENT_CHARS)
        if stripped != text:
            self.leading_space_hits = getattr(self, 'leading_space_hits', 0) + 1
        if stripped:
            self._at_paragraph_start = False
        return stripped

    def _drop_leading_space_char(self, char):
        if not self._leading_indent_active():
            return False
        if char in _LEADING_INDENT_CHARS:
            self.leading_space_hits = getattr(self, 'leading_space_hits', 0) + 1
            return True
        self._at_paragraph_start = False
        return False

    def _ensure_body_chinese_text_class(self, tag_text, attrs):
        return append_calibre_chinese_text_class(tag_text, attrs)

    def _maybe_inject_bilingual_style(self):
        if self._bilingual_style_injected or not self._bilingual_enabled():
            return
        self.result.append(BILINGUAL_STYLE_BLOCK)
        self._bilingual_style_injected = True

    def _maybe_inject_cjk_font_style(self):
        if self._cjk_font_style_injected or not self._cjk_font_unify_enabled():
            return
        block = cjk_font_style_block(
            self._cjk_font_policy(),
            output_locale=self.criteria[OUTPUT_LOCALE])
        if block:
            self.result.append(block)
            self._cjk_font_style_injected = True

    def handle_starttag(self, tag, attrs):
        ##print("Literal start tag:", self.get_starttag_text())
        ##print("Start tag:", tag)
        ##for attr in attrs:
        ##    print("     attr:", attr)

        tag_text = self.get_starttag_text()
        if tag == 'style':
            self._in_style = True
        elif tag == 'script':
            self._in_script = True
        if tag in _PRESERVE_SPACE_TAGS:
            self._preserve_space_depth += 1
        elif tag in _PARAGRAPH_START_TAGS and self._preserve_space_depth == 0:
            self._at_paragraph_start = True

        # Direction change, bilingual annotation, or CJK font unify needs body.calibre-chinese_text
        if (tag == "body") and (
                self.criteria[OUTPUT_ORIENTATION] != 0
                or self._bilingual_enabled()
                or self._cjk_font_unify_enabled()):
            tag_text = self._ensure_body_chinese_text_class(tag_text, attrs)
            if self._bilingual_enabled() and not self._bilingual_style_injected:
                # No </head> seen (unusual markup) — inject style before body.
                self._maybe_inject_bilingual_style()
            if self._cjk_font_unify_enabled() and not self._cjk_font_style_injected:
                self._maybe_inject_cjk_font_style()

        # if Chinese script is being changed, change language code inside of tags
        if self.converting and (self.criteria[CONVERSION_TYPE] != 0) and (self.language != None) and (self.zh_non_re.search(tag_text) == None):
            self.result.append(self.zh_re.sub(self.language, tag_text))
        else:
            self.result.append(tag_text)

    def handle_endtag(self, tag):
        if tag == 'style':
            self._in_style = False
        elif tag == 'script':
            self._in_script = False
        if tag in _PRESERVE_SPACE_TAGS and self._preserve_space_depth:
            self._preserve_space_depth -= 1
        if tag == "head":
            self._maybe_inject_bilingual_style()
            self._maybe_inject_cjk_font_style()
        self.result.append("</" + tag + ">")

##        print("End tag  :", tag)

    def handle_startendtag(self, tag,  attrs):
##        print("Literal start-end tag:", self.get_starttag_text())
##        print("Strt-End tag     :", tag)
##        for attr in attrs:
##            print("     attr:", attr)

        tag_name = (tag or '').lower()
        if tag_name in _PARAGRAPH_START_TAGS and self._preserve_space_depth == 0:
            self._at_paragraph_start = True

        # change language code inside of tags if Chinese script
        if (self.criteria[INPUT_SOURCE] == 0) and (self.criteria[CONVERSION_TYPE] != 0) and (self.language != None) and (self.zh_non_re.search(self.get_starttag_text()) == None):
            self.result.append(self.zh_re.sub(self.language, self.get_starttag_text()))
        else:
            self.result.append(self.get_starttag_text())

    def handle_data(self, text):
##        print("Data     :", text)

        text = self._consume_leading_indent(text)
        if not text:
            return

        if text.isspace():
##            print("handle_data is only whitespace")
            self.result.append(text)
        else:
            # Skip opaque machine content entirely:
            # - <style>: font-family / @font-face / CSS strings
            # - <script>: JS / JSON-LD literals
            # Quotes, vertical punctuation, and OpenCC all stay off here.
            if self._in_style or self._in_script:
                self.result.append(text)
                return

            if self.converting:
                if (self.criteria[OUTPUT_ORIENTATION] == 0) or (self.criteria[OUTPUT_ORIENTATION] == 2):
                    # Convert quotation marks
                    if (self.criteria[QUOTATION_TYPE] != 0):
                        text = self.replace_quotations(text)

                # Convert punctuation to vertical or horizontal using provided regular expression
                # self.criteria[PUNC_REGEX] is only set if vertical or horizontal change selected
                if self.criteria[PUNC_REGEX] != None:
                    text = self.multiple_replace(self.criteria[PUNC_REGEX], self.criteria[PUNC_DICT], text)

                if (self.criteria[OUTPUT_ORIENTATION] == 1):
                    # Convert quotation marks
                    if (self.criteria[QUOTATION_TYPE] != 0):
                        text = self.replace_quotations(text)

            # Convert text to traditional or simplified if needed.
##            print('handle_data CONVERSION_TYPE criteria = ', self.criteria[CONVERSION_TYPE])
            if self.criteria[CONVERSION_TYPE] != 0 and self.converting:
##                print('handle_data calling self.textConverter.convert(text)')
                if self._bilingual_enabled():
                    if hasattr(self.textConverter, 'convert_with_details'):
                        converted, spans = self.textConverter.convert_with_details(text)
                    else:
                        converted = self.textConverter.convert(text)
                        spans = None
                    self.result.append(format_bilingual_html(
                        text, converted, spans, mode=self._bilingual_mode()))
                else:
                    converted = self.textConverter.convert(text)
                    self.result.append(converted)
            else:
##                print('handle_data NOT calling self.textConverter.convert(text)')
                self.result.append(text)


    def handle_comment(self, data):
##        print('handle_comment raw data:', data)
##        print('handle_comment stripped data:', data.strip())
##        print('seltext_start_tag:', seltext_start_tag)
##        print('seltext_end_tag:', seltext_end_tag)
##        print('handle_comment self.criteria[INPUT_SOURCE]:', self.criteria[INPUT_SOURCE])
        if (self.criteria[INPUT_SOURCE] == 2) and (data.strip() == seltext_start_tag):
            self.converting = True
##            print('handle_comment converting set to True')
        elif (self.criteria[INPUT_SOURCE] == 2) and (data.strip() == seltext_end_tag):
            self.converting = False
##            print('handle_comment converting set to False')
        self.result.append("<!--" + data + "-->")
##        print("Comment  :", data)

    def handle_pi(self, data):
        self.result.append("<?" + data + ">")
##        print("<?  :", data)

    def handle_entityref(self, name):
        if name.lower() in _LEADING_SPACE_ENTITIES:
            if self._drop_leading_space_char('\u00a0'):
                return
        elif self._leading_indent_active():
            self._at_paragraph_start = False
        self.result.append("&" + name + ";")
##        c = chr(name2codepoint[name])
##        print("Named ent:", c)
##
    def handle_charref(self, name):
        char = None
        try:
            if name[:1].lower() == 'x':
                char = chr(int(name[1:], 16))
            else:
                char = chr(int(name))
        except (ValueError, OverflowError):
            char = None
        if char is not None and self._drop_leading_space_char(char):
            return
        self.result.append("&#" + name + ";")
##        if name.startswith('x'):
##            c = chr(int(name[1:], 16))
##        else:
##            c = chr(int(name))
##        print("Num ent  :", c)

    def handle_decl(self, data):
        self.result.append("<!" + data + ">")
##        print("Decl     :", data)

    def unknown_decl(self, data):
        self.result.append("<!" + data + ">")
##        print("Unknown Decl     :", data)


class TradSimpChinese(Tool):
    from calibre_plugins.chinese_text_conversion.resources.opencc_python.opencc import OpenCC

    converter = OpenCC(get_resource_file)

    # Create the HTML parser and pass in the converer
    parser = HTML_TextProcessor(converter)

    name = 'trad-simp-chinese'

    # If True the user can choose to place this tool in the plugins toolbar
    allowed_in_toolbar = True

    # If True the user can choose to place this tool in the plugins menu
    allowed_in_menu = True

    # The interface dialog
    dlg = None

    def create_action(self, for_toolbar=True):
        # Create an action, this will be added to the plugins toolbar and
        # the plugins menu
        ac = QAction(get_icons('images/TradSimpIcon.png'), _('Convert Chinese Text Simplified/Traditional'), self.gui)
        self.action = ac
        if not for_toolbar:
            # Register a keyboard shortcut for this toolbar action. We only
            # register it for the action created for the menu, not the toolbar,
            # to avoid a double trigger
            self.register_shortcut(ac, 'trad-simp_chinese', default_keys=('Ctrl+Shift+Alt+T',))

        # Pop up a window to ask if the user wants to convert the text
        ac.triggered.connect(self.dispatcher)

        # Initialize defaults for preferences
        self.prefs = getPrefs()
        self.prefsPrep()
        return ac

    def dispatcher(self):
        container = self.current_container  # The book being edited as a container object
        if not container:
            return show_notice(self.gui, _('No book open'),
                        _('Need to have a book open first.'), show=True)

        self.filesChanged = False
        self.changed_files = []

        from calibre_plugins.chinese_text_conversion.dialogs import ConversionDialog
        from calibre_plugins.chinese_text_conversion.resources.dialogs import ResultsDialog

        if self.dlg == None:
            self.dlg = ConversionDialog(self.gui, self.prefs, _h2v_master_dict, PUNC_OMITS)
        apply_ui_language_from_prefs(self.prefs)
        if hasattr(self, 'action') and self.action is not None:
            self.action.setText(_('Convert Chinese Text Simplified/Traditional'))
        self.dlg.apply_translations()
        if self.dlg.exec_():
            from calibre_plugins.chinese_text_conversion.library_flow import (
                languages_from_container, books_with_non_chinese_language,
                confirm_chinese_books_or_cancel,
                language_sense_clear_for_container,
            )
            container = self.current_container
            mi = container.mi
            title = (mi.title or '').strip() or _('Unknown')
            flagged = books_with_non_chinese_language(
                [(title, languages_from_container(container))])
            if flagged and language_sense_clear_for_container(container):
                flagged = []
            if not confirm_chinese_books_or_cancel(self.gui, flagged):
                return

            criteria = self.getCriteria()
            if criteria[ENABLE_VISION_OCR] and criteria[INPUT_SOURCE] == 0:
                from calibre_plugins.chinese_text_conversion.library_flow import (
                    OCR_LARGE_IMAGE_COUNT_THRESHOLD, count_image_resources)
                image_count = count_image_resources(self.current_container)
                if image_count >= OCR_LARGE_IMAGE_COUNT_THRESHOLD:
                    proceed = ask_confirm(
                        self.gui,
                        _('Vision OCR large job notice'),
                        _('Vision OCR large job summary').format(image_count),
                        det_msg=_('Vision OCR large job details'),
                        default_yes=False,
                        yes_text=_('Run OCR'),
                        no_text=_('Skip OCR'),
                    )
                    if not proceed:
                        criteria = criteria_with_ocr_enabled(criteria, False)
                if criteria[ENABLE_VISION_OCR]:
                    notice = get_missing_ocr_language_notice(criteria[INPUT_LOCALE])
                    if notice:
                        proceed = ask_confirm(
                            self.gui,
                            _('Vision OCR language notice'),
                            _('Vision OCR language notice summary'),
                            det_msg=format_ocr_language_notice_message(notice),
                            default_yes=False,
                            yes_text=_('Continue'),
                            no_text=_('Cancel'),
                        )
                        if not proceed:
                            return
            # Ensure any in progress editing the user is doing is present in the container
            self.boss.commit_all_editors_to_container()
            self.boss.add_savepoint(_('Before: Text Conversion'))

            # Set the conversion output language
            self.language = get_language_code(criteria)
            if self.language != "None":
                self.parser.setLanguageAttribute('lang=\"' + self.language + '\"')
            else:
                self.parser.setLanguageAttribute(None)

            try:
                conversion = get_configuration(criteria)
##                print("Conversion: ", conversion);
                if conversion == 'unsupported_conversion':
                    show_notice(self.gui, _('No Changes'),
                    _('The output configuration selected is not supported.\n Please use a different Input/Output Language Styles combination'), show=True)
                else:
                    QApplication.setOverrideCursor(QCursor(Qt.WaitCursor))
                    QApplication.processEvents()
                    self.converter.set_conversion(conversion)
                    self.converter.clear_replacement_counts()
                    apply_converter_segmentation(self.converter, criteria, verbose=True)
                    apply_converter_force_pivot(
                        self.converter, criteria, verbose=True)
                    apply_converter_mediawiki_zhconv(
                        self.converter, criteria, verbose=True)
                    self.process_files(criteria)
                    QApplication.restoreOverrideCursor()
            except Exception:
                QApplication.restoreOverrideCursor()
                # Something bad happened report the error to the user
                import traceback
                show_problem(self.gui, _('Failed'),
                    _('Failed to convert Chinese, click "Show details" for more info'),
                    det_msg=traceback.format_exc(), show=True)
                # Revert to the saved restore point
                self.boss.revert_requested(self.boss.global_undo.previous_container)
            else:
                if self.filesChanged:
                    # Show the user what changes we have made,
                    # allowing then to revert them if necessary
                    accepted = ResultsDialog(self.gui, self.changed_files).exec_()
                    if accepted == QDialog.Accepted:
                        self.boss.show_current_diff()
                    # Update the editor UI to take into account all the changes we
                    # have made
                    self.boss.apply_container_update_to_gui()
                elif conversion != 'unsupported_conversion':
                    show_notice(self.gui, _('No Changes'),
                                _('No text meeting your criteria was found to change.\nNo changes made.'), show=True)
                if conversion != 'unsupported_conversion':
                    from calibre_plugins.chinese_text_conversion.library_flow import (
                        format_conversion_diagnostics_log,
                    )
                    diagnostic_log = format_conversion_diagnostics_log(self.converter)
                    if diagnostic_log:
                        show_notice(
                            self.gui,
                            _('Conversion diagnostics'),
                            _('Conversion completed with suspicious text that may need review.'),
                            det_msg=diagnostic_log,
                            show=True)

    def process_files(self, criteria):
        container = self.current_container  # The book being edited as a container object

        if criteria[INPUT_SOURCE] == 1 or criteria[INPUT_SOURCE] == 2:
            # Only convert the selected file
            name = editor_name(self.gui.central.current_editor)
            if not name or container.mime_map[name] not in OEB_DOCS:
                return show_notice(self.gui, _('Cannot Process'),
                        _('No file open for editing or the current file is not an (x)html file.'), show=True)

            data = container.raw_data(name)
            htmlstr = self.parser.processText(data, criteria)
            if htmlstr != data:
                self.filesChanged = True
                self.changed_files.append(name)
                container.dirty(name)
                container.open(name, 'w').write(htmlstr)
            if criteria[BILINGUAL_ANNOTATION] and criteria[CONVERSION_TYPE] != 0:
                if ensure_bilingual_annotation_css(container, self.changed_files):
                    self.filesChanged = True
            if apply_cjk_font_policy(
                    container, criteria, self.changed_files, CJK_FONT_POLICY):
                self.filesChanged = True
            if apply_paragraph_gap_if_enabled(
                    container, criteria, self.changed_files) == 'added':
                self.filesChanged = True

        elif criteria[INPUT_SOURCE] == 0:
            # Cover the entire book
            # Set metadata and Table of Contents (TOC) if language changed
            if criteria[CONVERSION_TYPE] != 0 and criteria[INCLUDE_METADATA]:
                self.filesChanged = set_metadata_toc(container, self.language, criteria, self.changed_files, self.converter)

            # Check for orientation change
            direction_changed = False
            if criteria[OUTPUT_ORIENTATION] != 0:
                direction_changed = set_flow_direction(container, criteria, self.changed_files, self.converter)

            # Cover the text portion
            from calibre_plugins.chinese_text_conversion.resources.dialogs import ShowProgressDialog
            d = ShowProgressDialog(self.gui, container, OEB_DOCS, criteria, self.parser.processText, _('Converting'))
            cancelled_msg = ''
            if d.wasCanceled():
                cancelled_msg = ' (cancelled)'
            self.filesChanged = self.filesChanged or (not d.clean) or direction_changed
            self.changed_files.extend(d.changed_files)
            if criteria[BILINGUAL_ANNOTATION] and criteria[CONVERSION_TYPE] != 0:
                if ensure_bilingual_annotation_css(container, self.changed_files):
                    self.filesChanged = True
            if apply_cjk_font_policy(
                    container, criteria, self.changed_files, CJK_FONT_POLICY):
                self.filesChanged = True
            if apply_paragraph_gap_if_enabled(
                    container, criteria, self.changed_files) == 'added':
                self.filesChanged = True
            ocr_changed_files, _ocr_samples, _ocr_stats = maybe_enrich_images_with_vision_ocr(
                container, criteria, self.converter)
            if ocr_changed_files:
                self.filesChanged = True
                self.changed_files.extend(ocr_changed_files)
            from calibre_plugins.chinese_text_conversion.resources.strip_resources import (
                apply_resource_stripping,
            )
            if apply_resource_stripping(container, criteria, self.changed_files):
                self.filesChanged = True

    def prefsPrep(self):
        prepare_prefs(self.prefs)

    def getCriteria(self):
        return build_criteria(self.prefs)


def prepare_prefs(prefs):
    changed = False
    # Default settings for dialog widgets
    if prefs == {}:
        prefs['input_source'] = 0
        prefs['conversion_type'] = 0
        prefs['input_locale'] = 0
        prefs['output_locale'] = 0
        prefs['input_locale_user_set'] = False
        prefs['output_locale_user_set'] = False
        prefs['use_target_phrases'] = True
        prefs['use_jieba_segmentation'] = True
        prefs['quotation_type'] = 0
        prefs['output_orientation'] = 0
        prefs['output_orientation_user_set'] = False
        prefs['symbol_profile_user_set'] = False
        prefs['update_punctuation'] = False
        prefs['punc_omits'] = PUNC_OMITS
        prefs['enable_vision_ocr_enhancement'] = False
        prefs['include_metadata'] = True
        prefs['bilingual_annotation'] = False
        prefs['bilingual_annotation_mode'] = 'full'
        prefs['force_pivot_conversion'] = True
        prefs['append_conversion_suffix'] = True
        prefs['suffix_timestamp_format'] = SUFFIX_TIMESTAMP_DEFAULT
        prefs['use_conversion_date'] = True
        prefs['store_conversion_info_in_comments'] = True
        prefs['cjk_font_policy'] = 'keep'
        prefs['remove_embedded_fonts'] = False
        prefs['remove_image_files'] = False
        prefs['remove_leading_spaces'] = False
        prefs['add_paragraph_gap'] = False
        prefs['ui_language'] = detect_calibre_ui_language()
        prefs['profile_ui_language'] = prefs['ui_language']
        prefs['has_user_preferences'] = False
        prefs['about_shown'] = False
        changed = True

    prefs.defaults['input_source'] = 0
    prefs.defaults['conversion_type'] = 0
    prefs.defaults['input_locale'] = 0
    prefs.defaults['output_locale'] = 0
    prefs.defaults['input_locale_user_set'] = False
    prefs.defaults['output_locale_user_set'] = False
    prefs.defaults['use_target_phrases'] = True
    prefs.defaults['use_jieba_segmentation'] = True
    prefs.defaults['use_mediawiki_zhconv'] = True
    prefs.defaults['quotation_type'] = 0
    prefs.defaults['output_orientation'] = 0
    prefs.defaults['output_orientation_user_set'] = False
    prefs.defaults['symbol_profile_user_set'] = False
    prefs.defaults['update_punctuation'] = False
    prefs.defaults['punc_omits'] = PUNC_OMITS
    prefs.defaults['enable_vision_ocr_enhancement'] = False
    prefs.defaults['include_metadata'] = True
    prefs.defaults['bilingual_annotation'] = False
    prefs.defaults['bilingual_annotation_mode'] = 'full'
    prefs.defaults['force_pivot_conversion'] = True
    prefs.defaults['append_conversion_suffix'] = True
    prefs.defaults['suffix_timestamp_format'] = SUFFIX_TIMESTAMP_DEFAULT
    prefs.defaults['use_conversion_date'] = True
    prefs.defaults['store_conversion_info_in_comments'] = True
    prefs.defaults['cjk_font_policy'] = 'keep'
    prefs.defaults['remove_embedded_fonts'] = False
    prefs.defaults['remove_image_files'] = False
    prefs.defaults['remove_leading_spaces'] = False
    prefs.defaults['add_paragraph_gap'] = False
    prefs.defaults['ui_language'] = detect_calibre_ui_language()
    prefs.defaults['profile_ui_language'] = prefs.defaults['ui_language']
    prefs.defaults['has_user_preferences'] = False
    prefs.defaults['about_shown'] = True
    prefs.defaults['about_latest_update_seen_version'] = ''
    prefs.defaults['about_ebbinghaus_card_seen'] = False

    # Legacy migration: older versions defaulted this to False.
    # Run once so existing users align with new default behavior.
    if not prefs.get('use_target_phrases_migrated_default_true', False):
        if not prefs.get('use_target_phrases', False):
            prefs['use_target_phrases'] = True
            changed = True
        prefs['use_target_phrases_migrated_default_true'] = True
        changed = True

    if not prefs.get('use_jieba_segmentation_migrated_default_true', False):
        if not prefs.get('use_jieba_segmentation', False):
            prefs['use_jieba_segmentation'] = True
            changed = True
        prefs['use_jieba_segmentation_migrated_default_true'] = True
        changed = True

    # Migrate boolean append_conversion_suffix → suffix_timestamp_format.
    if 'suffix_timestamp_format' not in prefs:
        prefs['suffix_timestamp_format'] = normalize_suffix_timestamp_format(
            None, append_conversion_suffix=prefs.get(
                'append_conversion_suffix', True))
        changed = True
    else:
        prefs['suffix_timestamp_format'] = normalize_suffix_timestamp_format(
            prefs.get('suffix_timestamp_format'))
    # Keep the legacy boolean in sync for older code paths / tooling.
    enabled = suffix_timestamp_enabled(prefs['suffix_timestamp_format'])
    if bool(prefs.get('append_conversion_suffix', True)) != enabled:
        prefs['append_conversion_suffix'] = enabled
        changed = True

    if changed:
        prefs.commit()


def build_criteria(prefs):
    punc_dict = {}
    punc_regex = None

    if prefs['update_punctuation'] and (len(prefs['punc_omits']) != len(_h2v_master_dict.keys())):
        h2v = {}
        omit_set = set(prefs['punc_omits'])
        for key in _h2v_master_dict.keys():
            if key not in omit_set:
                h2v[key] = _h2v_master_dict[key]

        h2v_dict_regex = re.compile("(%s)" % "|".join(map(re.escape, h2v.keys())))
        v2h = {v: k for k, v in h2v.items()}
        v2h_dict_regex = re.compile("(%s)" % "|".join(map(re.escape, v2h.keys())))

        if prefs['output_orientation'] == 1:
            punc_dict = v2h
            punc_regex = v2h_dict_regex
        elif prefs['output_orientation'] == 2:
            punc_dict = h2v
            punc_regex = h2v_dict_regex

    return (
        prefs['input_source'], prefs['conversion_type'], prefs['input_locale'],
        prefs['output_locale'], prefs['use_target_phrases'], prefs['quotation_type'],
        prefs['output_orientation'], prefs['update_punctuation'], punc_dict, punc_regex,
        prefs.get('enable_vision_ocr_enhancement', False),
        prefs.get('include_metadata', True),
        prefs.get('bilingual_annotation', False),
        prefs.get('use_jieba_segmentation', True),
        prefs.get('force_pivot_conversion', True),
        suffix_timestamp_enabled(prefs.get(
            'suffix_timestamp_format',
            normalize_suffix_timestamp_format(
                None, append_conversion_suffix=prefs.get(
                    'append_conversion_suffix', True)))),
        normalize_cjk_font_policy(prefs.get('cjk_font_policy', 'keep')),
        normalize_bilingual_mode(prefs.get('bilingual_annotation_mode', 'full')),
        prefs.get('store_conversion_info_in_comments', True),
        prefs.get('remove_embedded_fonts', False),
        prefs.get('remove_image_files', False),
        normalize_suffix_timestamp_format(
            prefs.get('suffix_timestamp_format'),
            append_conversion_suffix=prefs.get(
                'append_conversion_suffix', True)),
        prefs.get('use_mediawiki_zhconv', True),
        prefs.get('use_conversion_date', True),
        prefs.get('remove_leading_spaces', False),
        prefs.get('add_paragraph_gap', False))


def criteria_has_selected_work(criteria):
    """True when the chosen options can still change the book."""
    if criteria[CONVERSION_TYPE] != 0:
        return True
    if criteria[QUOTATION_TYPE] != 0:
        return True
    if criteria[OUTPUT_ORIENTATION] != 0:
        return True
    if criteria[ENABLE_VISION_OCR]:
        return True
    if len(criteria) > CJK_FONT_POLICY:
        if normalize_cjk_font_policy(criteria[CJK_FONT_POLICY]) != CJK_FONT_POLICY_KEEP:
            return True
    if len(criteria) > REMOVE_EMBEDDED_FONTS and criteria[REMOVE_EMBEDDED_FONTS]:
        return True
    if len(criteria) > REMOVE_IMAGE_FILES and criteria[REMOVE_IMAGE_FILES]:
        return True
    if len(criteria) > REMOVE_LEADING_SPACES and criteria[REMOVE_LEADING_SPACES]:
        return True
    if len(criteria) > ADD_PARAGRAPH_GAP and criteria[ADD_PARAGRAPH_GAP]:
        return True
    return False


def criteria_with_ocr_enabled(criteria, enabled):
    values = list(criteria)
    values[ENABLE_VISION_OCR] = bool(enabled)
    return tuple(values)


def apply_converter_segmentation(converter, criteria, verbose=False):
    """Apply Jieba (default) or OpenCC mmseg segmentation to a converter."""
    from calibre_plugins.chinese_text_conversion.resources.opencc_python.opencc import (
        SEGMENTATION_JIEBA, SEGMENTATION_MMSEG,
    )
    use_jieba = False
    if criteria is not None and len(criteria) > USE_JIEBA_SEGMENTATION:
        use_jieba = bool(criteria[USE_JIEBA_SEGMENTATION])
    mode = SEGMENTATION_JIEBA if use_jieba else SEGMENTATION_MMSEG
    converter.set_segmentation_mode(mode)
    if verbose:
        print(_('OpenCC segmentation mode: {0}').format(mode))
    return mode


def apply_converter_force_pivot(converter, criteria, verbose=False):
    """Enable coverage-first pivot only for bilingual Simplified->Traditional."""
    enabled = bool(
        criteria is not None
        and len(criteria) > FORCE_PIVOT_CONVERSION
        and criteria[CONVERSION_TYPE] == 2
        and criteria[BILINGUAL_ANNOTATION]
        and criteria[FORCE_PIVOT_CONVERSION])
    converter.set_force_pivot_conversion(enabled)
    if verbose:
        print(_('Forced pivot conversion: {0}').format(
            _('enabled') if enabled else _('disabled')))
    return enabled


def mediawiki_target_locale(criteria):
    """
    Map plugin criteria to a MediaWiki / zhconv locale tag, or None to skip.
    Uses regional tags (zh-cn/zh-tw/zh-hk) when target phrases are on; otherwise
    script-only zh-hans / zh-hant. Japan kanji paths are not supported.
    """
    if criteria is None or len(criteria) <= USE_MEDIAWIKI_ZHCONV:
        return None
    if not criteria[USE_MEDIAWIKI_ZHCONV]:
        return None
    conversion_type = criteria[CONVERSION_TYPE]
    if conversion_type == 0:
        return None
    output_locale = criteria[OUTPUT_LOCALE]
    if output_locale == 3:
        return None
    use_phrases = bool(criteria[USE_TARGET_PHRASES])
    if conversion_type == 1:
        # Traditional -> Simplified (mainland only in supported configs)
        return 'zh-cn' if use_phrases else 'zh-hans'
    if conversion_type == 2:
        # Simplified -> Traditional
        if output_locale == 1:
            return 'zh-hk' if use_phrases else 'zh-hant'
        if output_locale == 2:
            return 'zh-tw' if use_phrases else 'zh-hant'
        return 'zh-hant'
    if conversion_type == 3:
        # Traditional -> Traditional (regional)
        if output_locale == 1:
            return 'zh-hk' if use_phrases else 'zh-hant'
        if output_locale == 2:
            return 'zh-tw' if use_phrases else 'zh-hant'
        return 'zh-hant'
    return None


def apply_converter_mediawiki_zhconv(converter, criteria, verbose=False):
    """
    Optional Wikipedia regional-word pass after OpenCC.
    Uses the locale word list from vendored gumblex/zhconv (zh2TW, zh2HK, zh2CN).
    Does not apply zh2Hant / zh2Hans, so character choices stay with OpenCC.
    """
    locale = mediawiki_target_locale(criteria)
    conversion = getattr(converter, 'conversion', None)
    if (
            locale is None
            or conversion in (None, 'no_conversion', 'unsupported_conversion')):
        if hasattr(converter, 'set_post_convert'):
            converter.set_post_convert(None)
        if verbose:
            print(_('MediaWiki zhconv layer: {0}').format(_('disabled')))
        return None

    from calibre_plugins.chinese_text_conversion.resources.zhconv_loader import (
        convert_text, has_regional_locale, is_available)

    if not has_regional_locale(locale):
        if hasattr(converter, 'set_post_convert'):
            converter.set_post_convert(None)
        if verbose:
            print(_('MediaWiki zhconv layer: {0}').format(
                _('skipped; OpenCC keeps the characters')))
        return None

    if not is_available():
        if hasattr(converter, 'set_post_convert'):
            converter.set_post_convert(None)
        if verbose:
            print(_('MediaWiki zhconv layer unavailable; skipping'))
        return None

    label = 'zhconv:{0}'.format(locale)

    def _post(text, _locale=locale, _converter=converter):
        update = None
        lock = getattr(_converter, 'extension_zhconv_update', None)
        if callable(lock):
            try:
                update = lock()
            except Exception:
                update = None
        return convert_text(text, _locale, update=update)

    converter.set_post_convert(_post, label=label)
    if verbose:
        print(_('MediaWiki zhconv layer: {0}').format(label))
    return locale


def getPrefs():
    from calibre.utils.config import JSONConfig
    plugin_prefs = JSONConfig('plugins/{0}_ChineseConversion_settings'.format(PLUGIN_SAFE_NAME))

##    print('getPrefs preferences')
##    print(plugin_prefs['input_source'])           # 0=whole book, 1=current file, 2=selected text
##
##    print(plugin_prefs['conversion_type'])        # 0=No change, 1=trad->simp, 2=simp->trad, 3=trad->trad
##    print(plugin_prefs['input_locale'])           # 0=Mainland, 1=Hong Kong, 2=Taiwan 3=Japan
##    print(plugin_prefs['output_locale'])          # 0=Mainland, 1=Hong Kong, 2=Taiwan 3=Japan
##    print(plugin_prefs['use_target_phrases'])     # True/False
##
##    print(plugin_prefs['quotation_type'])         # 0=No change, 1=Western, 2=East Asian
##
##    print(plugin_prefs['output_orientation'])     # 0=No change, 1=Horizontal, 2=Vertical
##
##    print(plugin_prefs['update_punctuation'])     # True/False
##
##    print(plugin_prefs['punc_omits'])             # Horizontal mark string in horizontal/vertical
##                                                  # dictionary pairs that is NOT to be used. No
##                                                  # space between marks in string.
    return plugin_prefs


def get_language_code(criteria):
    """
    :param criteria: the description of the desired conversion
    :return: 'zh-Hans-CN', 'zh-Hant-TW', 'zh-Hant-HK', or 'None'
    """
    from calibre_plugins.chinese_text_conversion.script_tags import (
        conversion_language_code)
    return conversion_language_code(
        criteria[CONVERSION_TYPE],
        criteria[INPUT_LOCALE],
        criteria[OUTPUT_LOCALE]) or 'None'


def maybe_enrich_images_with_vision_ocr(container, criteria, converter, progress_callback=None):
    if (len(criteria) > REMOVE_IMAGE_FILES and criteria[REMOVE_IMAGE_FILES]):
        return [], [], {
            'images_recognized': 0,
            'recognized_images': [],
            'text_results': 0,
            'sample_results': [],
            'image_file_count': 0,
            'reason': 'images_removed',
        }
    if not criteria[ENABLE_VISION_OCR] or not is_vision_ocr_supported():
        return [], [], {
            'images_recognized': 0,
            'recognized_images': [],
            'text_results': 0,
            'sample_results': [],
            'image_file_count': 0,
            'reason': 'disabled_or_unsupported',
        }

    changed_files = []
    ocr_cache = {}
    preview_samples = []
    recognized_images = set()
    text_results = 0
    sample_results = []
    recognized_no_change = 0
    preferred_languages = get_preferred_ocr_languages(criteria[INPUT_LOCALE])
    file_list = [i[0] for i in container.mime_map.items() if i[1] in OEB_DOCS]
    image_files = [name for name, mt in container.mime_map.items() if (mt or '').startswith('image/')]
    processed_images = set()

    def on_image_processed(image_name):
        if image_name in processed_images:
            return
        processed_images.add(image_name)
        if progress_callback is not None:
            progress_callback(len(processed_images), len(image_files), image_name)

    for name in file_list:
        data = container.raw_data(name)
        htmlstr, changed, samples, stats = enrich_images_with_ocr(
            container,
            name,
            data,
            converter,
            ocr_cache=ocr_cache,
            preferred_languages=preferred_languages,
            progress_callback=on_image_processed,
        )
        if changed and htmlstr != data:
            container.dirty(name)
            container.open(name, 'w').write(htmlstr)
            changed_files.append(name)
        for sample in samples:
            if len(preview_samples) >= 3:
                break
            preview_samples.append(sample)
        for result in stats.get('sample_results', []):
            if len(sample_results) >= 3:
                break
            sample_results.append(result)
        recognized_images.update(stats.get('recognized_images', []))
        text_results += int(stats.get('text_results', 0) or 0)
        recognized_no_change += int(stats.get('recognized_no_change', 0) or 0)
    return changed_files, preview_samples, {
        'images_recognized': len(recognized_images),
        'recognized_images': sorted(recognized_images),
        'text_results': text_results,
        'sample_results': sample_results[:3],
        'recognized_no_change': recognized_no_change,
        'image_file_count': len(image_files),
        'reason': (
            'no_image_resources' if len(image_files) == 0
            else ('ocr_no_delta' if recognized_no_change > 0 and text_results == 0 else '')
        ),
    }


def consume_last_ocr_preview_samples():
    global _LAST_OCR_PREVIEW_SAMPLES
    samples = list(_LAST_OCR_PREVIEW_SAMPLES)
    _LAST_OCR_PREVIEW_SAMPLES = []
    return samples


def consume_last_ocr_summary_stats():
    global _LAST_OCR_SUMMARY_STATS
    stats = dict(_LAST_OCR_SUMMARY_STATS or {})
    _LAST_OCR_SUMMARY_STATS = None
    return stats


def set_metadata_toc(container, language, criteria, changed_files, converter):
    # Returns True if either the metadata or TOC files changed
    # changed_files is updated

    opfChanged = False
    tocChanged = False
    # List of dc items in OPF file that get a simple text replacement
    # Add more items to this list if needed
    dc_list = ['//opf:metadata/dc:title',
               '//opf:metadata/dc:description',
               '//opf:metadata/dc:publisher',
               '//opf:metadata/dc:subject',
               '//opf:metadata/dc:contributor',
               '//opf:metadata/dc:coverage',
               '//opf:metadata/dc:rights'];
    # Update the OPF metadata
    # The language and creator fields are special
    # Only update the dc language if the original language was a Chinese type and epub format
    if language != "None":
        if container.book_type == u'epub':
            items = container.opf_xpath('//opf:metadata/dc:language')
            if len(items) > 0:
                for item in items:
                    old_item = item.text
                    if re.search(r'zh-\w+|zh', item.text, flags=re.IGNORECASE) is not None:
                        item.text = language
                    if item.text != old_item:
                        opfChanged = True
    # Update the creator text and file-as only (never id/role/scheme/etc.).
    items = container.opf_xpath('//opf:metadata/dc:creator')
    if len(items) > 0:
        for item in items:
            old_item = item.text
            if (item.text != None):
                item.text = converter.convert(item.text)
                if item.text != old_item:
                    opfChanged = True
            for attribute in list(item.attrib):
                # Match bare or namespaced file-as (e.g. file-as, opf:file-as).
                local_name = attribute.split('}')[-1].split(':')[-1]
                if local_name != 'file-as':
                    continue
                old_attr = item.attrib[attribute]
                if old_attr is None:
                    continue
                new_attr = converter.convert(old_attr)
                if new_attr != old_attr:
                    item.attrib[attribute] = new_attr
                    opfChanged = True
    # Update the remaining dc items using a loop
    for dc_item in dc_list:
        items = container.opf_xpath(dc_item)
        if len(items) > 0:
            for item in items:
                old_item = item.text
                if (item.text != None):
                    item.text = converter.convert(item.text)
                    if item.text != old_item:
                        opfChanged = True

    # Update the TOC - Do this after modifying the OPF data
    # Just grab all <text> fields (AKA "title" attribute in a TOC object)
    # and convert to the desired Chinese. Let Calibre set the title and
    # language automatically from the OPF file modified earlier
    book_toc = get_toc(container)
    for item in book_toc.iterdescendants():
        if(item.title != None):
            old_title = item.title
            item.title = converter.convert(item.title)
            if old_title != item.title:
                tocChanged = True

    # Update the files with the changes
    if tocChanged:
        commit_toc(container, book_toc)
        container.dirty(book_toc.toc_file_name)
        changed_files.append(book_toc.toc_file_name)
    if opfChanged:
        container.dirty(container.opf_name)
        changed_files.append(container.opf_name)
    return(tocChanged or opfChanged)


def add_flow_direction_properties(rule, orientation_value, break_value):
    rule_changed = False
    if rule.style['writing-mode'] != orientation_value:
        rule.style['writing-mode'] = orientation_value
        rule_changed = True

    if rule.style['-epub-writing-mode'] != orientation_value:
        rule.style['-epub-writing-mode'] = orientation_value
        rule_changed = True

    if rule.style['-webkit-writing-mode'] != orientation_value:
        rule.style['-webkit-writing-mode'] = orientation_value
        rule_changed = True

    if rule.style['line-break'] != break_value:
        rule.style['line-break'] = break_value
        rule_changed = True

    if rule.style['-webkit-line-break'] != break_value:
        rule.style['-webkit-line-break'] = break_value
        rule_changed = True

    return rule_changed

def set_flow_direction(container, criteria, changed_files, converter):
    # Open OPF and set flow
    flow = 'default'
    if criteria[OUTPUT_ORIENTATION] == 2:
        flow = 'rtl'
    elif criteria[OUTPUT_ORIENTATION] == 1:
        flow = 'ltr'
    # Look for the 'spine' element and change the direction attribute
    items = container.opf_xpath('//opf:spine')
    fileChanged = False
    if len(items) > 0:
        for item in items:
            if 'page-progression-direction' in item.attrib:
                if item.attrib['page-progression-direction'] != flow:
                    fileChanged = True
            else:
                fileChanged = True
            item.attrib['page-progression-direction'] = flow
    if fileChanged:
        container.dirty(container.opf_name)
        if container.opf_name not in changed_files:
            changed_files.append(container.opf_name)
    # Open CSS and set layout direction in the body section
    if criteria[OUTPUT_ORIENTATION] == 1:
        orientation = 'horizontal-tb'
        orientation_azw3 = 'horizontal-lr'
        break_rule = 'auto'
    if criteria[OUTPUT_ORIENTATION] == 2:
        orientation = 'vertical-rl'
        orientation_azw3 = 'vertical-rl'
        break_rule = 'normal'

    if container.book_type == u'azw3':
        items = container.opf_xpath('//opf:metadata/opf:meta')
        found_name = False
        if len(items) > 0:
            for item in items:
                if 'name' in item.attrib and 'content' in item.attrib:
                    if item.attrib['name'] == 'primary-writing-mode':
                        found_name = True
                        if item.attrib['content'] != orientation_azw3:
                            item.attrib['content'] = orientation_azw3
                            fileChanged = True

        if found_name == False:
            #Create a meta tag with attributes
            metadata = container.opf_xpath('//opf:metadata')[0]
            item = metadata.makeelement('meta')
            item.set('name', 'primary-writing-mode')
            item.set('content', orientation_azw3)
            container.insert_into_xml(metadata, item)
            fileChanged = True

        if fileChanged:
            container.dirty(container.opf_name)
            if container.opf_name not in changed_files:
                changed_files.append(container.opf_name)

    addedCSSRules = False
    # Class selector is not affected by @namespace. A type selector such as
    # body is serialized as |body (no namespace) and misses XHTML <body>.
    orientation_selector = u'.calibre-chinese_text'

    # Loop through all the files in the ebook looking for CSS style sheets
    # Update the CSS .calibre class if this was a Calibre converted file
    for name, mt in container.mime_map.items():
        if mt in OEB_STYLES:
            # Get the sheet as a python css_parser CSSStyleSheet object
            sheet = container.parsed(name)
            # If this is a Calibre created ebook, add CSS rules to .calibre class
            rules = (rule for rule in sheet if rule.type == rule.STYLE_RULE)
            for rule in rules:
                for selector in rule.selectorList:
                    sel_text = selector.selectorText
                    if sel_text in (orientation_selector, u'body.calibre-chinese_text'):
                        addedCSSRules = True
                        if add_flow_direction_properties(rule, orientation, break_rule):
                            fileChanged = True
                            changed_files.append(name)
                            container.dirty(name)
                        break
                    if _selector_targets_document_element(sel_text):
                        if add_flow_direction_properties(rule, orientation, break_rule):
                            fileChanged = True
                            changed_files.append(name)
                            container.dirty(name)
                        break

    # If no orientation override is found in any css file, add one to every css file.
    # Use a class selector so a default @namespace cannot rewrite it to |body.
    if not addedCSSRules:
        for name, mt in container.mime_map.items():
            if mt in OEB_STYLES:
                # Get the sheet as a python css_parser CSSStyleSheet object
                sheet = container.parsed(name)
                # Create a style rule for body.
                # calibre 9.20's kgcss compat layer rejects CSSStyleRule(selectorText=...).
                sheet.add(u'%s { writing-mode: %s; -epub-writing-mode: %s; '
                          u'-webkit-writing-mode: %s; line-break: %s; -webkit-line-break: %s }' % (
                              orientation_selector, orientation, orientation,
                              orientation, break_rule, break_rule))
                fileChanged = True
                changed_files.append(name)
                container.dirty(name)
    return fileChanged


def _selector_targets_document_element(selector_text):
    """True when the selector subject is html or body in the default namespace.

    Descendant subjects (body img) and class-only rules (.hori) are left alone.
    A leading | marks the null namespace, which does not match XHTML elements.
    """
    text = (selector_text or u'').strip()
    if not text or u'*' in text or text.startswith(u'|'):
        return False
    subject = re.split(r'\s*[>+~]\s*|\s+', text)[-1]
    if subject.startswith(u'|'):
        return False
    return bool(re.match(r'^(html|body)(?=$|[.#:\[])', subject))


def _find_stylesheet_rule(sheet, selector_text):
    for rule in sheet:
        if rule.type != rule.STYLE_RULE:
            continue
        for selector in rule.selectorList:
            if selector.selectorText == selector_text:
                return rule
    return None


def _normalize_css_text(css_text):
    return ''.join(str(css_text or '').split())


def _ensure_style_rule(sheet, selector_text, css_text):
    """
    Ensure a style rule exists with the given declarations.
    Rewrites in place when present; appends when missing.
    Returns True if the stylesheet was modified.
    """
    rule = _find_stylesheet_rule(sheet, selector_text)
    if rule is None:
        sheet.add(u'%s { %s }' % (selector_text, css_text))
        return True
    if _normalize_css_text(rule.style.cssText) == _normalize_css_text(css_text):
        return False
    rule.style.cssText = css_text
    return True


def ensure_bilingual_annotation_css(container, changed_files):
    """
    Ensure bilingual annotation CSS is present and up to date in stylesheets.
    Rewrites existing .ctc-bi / .ctc-bi-rt / .ctc-bi-pair rules when layout CSS changes.
    Returns True if any stylesheet was modified.
    """
    file_changed = False
    for name, mt in container.mime_map.items():
        if mt not in OEB_STYLES:
            continue
        sheet = container.parsed(name)
        sheet_changed = False
        if _ensure_style_rule(sheet, u'.ctc-bi', BILINGUAL_BI_STYLE_CSS_TEXT):
            sheet_changed = True
        if _ensure_style_rule(sheet, u'.ctc-bi-main', BILINGUAL_MAIN_STYLE_CSS_TEXT):
            sheet_changed = True
        if _ensure_style_rule(sheet, u'.ctc-bi-rt', BILINGUAL_RT_STYLE_CSS_TEXT):
            sheet_changed = True
        if _ensure_style_rule(sheet, u'.ctc-bi-pair', BILINGUAL_PAIR_STYLE_CSS_TEXT):
            sheet_changed = True
        if _ensure_style_rule(
                sheet, u'.ctc-bi-pair>.ctc-bi-main', BILINGUAL_PAIR_MAIN_STYLE_CSS_TEXT):
            sheet_changed = True
        if _ensure_style_rule(
                sheet, u'.ctc-bi-pair>.ctc-bi-rt', BILINGUAL_PAIR_RT_STYLE_CSS_TEXT):
            sheet_changed = True
        if not sheet_changed:
            continue

        file_changed = True
        if name not in changed_files:
            changed_files.append(name)
        container.dirty(name)
    return file_changed


def get_configuration(criteria):
    """
    :param criteria: the description of the desired conversion
    :return a tuple of the conversion direction and the output format:
      1) 'hk2s', 'hk2t', 'hk2tw', 'jp2t', 's2hk', 's2t', 's2tw', 's2twp', 't2hk', 't2hkp', 't2jp', 't2s', 't2tw', 'tw2hk', 'tw2s', 'tw2sp', 'tw2t', 'no_conversion', or 'unsupported_conversion'
    """
    conversion_mode = criteria[CONVERSION_TYPE]
    input_type = criteria[INPUT_LOCALE]
    output_type = criteria[OUTPUT_LOCALE]
    use_target_phrasing = criteria[USE_TARGET_PHRASES]

    configuration = 'unsupported_conversion'

    if conversion_mode == 0:
        #no conversion desired
        configuration = 'no_conversion'

    elif conversion_mode == 1:
        #trad to simp
        if input_type == 0:         # mainland
            if output_type == 0:    # mainland
                configuration = 't2s'
            elif output_type == 3:     # Japan
                configuration = 't2jp' # traditional Chinese hanzi to simplified modern Japanese kanji
            else: # HK or TW
                configuration = 'unsupported_conversion'
        elif input_type == 1:       # Hong Kong
            if output_type != 0:    # not mainland
                configuration = 'unsupported_conversion'
            else:
                configuration = 'hk2s'
                if use_target_phrasing:
                    configuration = 'hk2sp'
        elif input_type == 2:       # Taiwan
            if output_type != 0:    # not mainland
                configuration = 'unsupported_conversion'
            else:
                configuration = 'tw2s'
                if use_target_phrasing:
                    configuration += 'p'
        else:
            # Japan is simplified kanji only
            configuration = 'unsupported_conversion'

    elif conversion_mode == 2:
        #simp to trad
        if input_type == 0:             #mainland
            if output_type == 0:        # mainland
                configuration = 's2t'
            elif output_type == 1:      # Hong Kong
                configuration = 's2hk'
                if use_target_phrasing:
                    configuration += 'p'
            elif output_type == 2:       # Taiwan
                configuration = 's2tw'
                if use_target_phrasing:
                    configuration += 'p'
            else:
                # Japan
                configuration = 'unsupported_conversion'
        elif input_type == 3:          # Japan
            if output_type == 0:       # mainland
                configuration = 'jp2t' #Simplified modern Japanese kanji to traditional Chinese hanzi
            else:
                # HK or TW
                configuration = 'unsupported_conversion'
        else:
            # HK or TW are traditional only
            configuration = 'unsupported_conversion'

    else:
        #trad to trad
        if input_type == 0:             # mainland
            if output_type == 0:        # mainland
                configuration = 'no_conversion' # does nothing
            elif output_type == 1:        # Hong Kong
                configuration = 't2hk'
            elif output_type == 2:      # Taiwan
                configuration = 't2tw'
            else:                       # mainland
                # Japan is invalid
                configuration = 'unsupported_conversion'
        elif input_type == 1:           # Hong Kong
            if output_type == 0:
                configuration = 'hk2t'
            elif output_type == 1:        # Hong Kong
                configuration = 'no_conversion' # does nothing
            elif output_type == 2:      # Taiwan
                configuration = 'hk2tw'
            else:
                configuration = 'unsupported_conversion'
        elif input_type == 2:           # Taiwan
            if output_type == 0:
                configuration = 'tw2t'
            elif output_type == 1:        # Hong Kong
                configuration = 'tw2hk'
            elif output_type == 2:        # Taiwan
                configuration = 'no_conversion' # does nothing
            else:
                configuration = 'unsupported_conversion'
        else:
            #JP is simplified kanji only
            configuration = 'unsupported_conversion'

    return configuration

def cli_get_criteria(args):
    #Note: criteria is a tuple of the form:
    #criteria = (
    #        process_single_file(BOOL), output_mode(INT), input_locale(INT),
    #        output_locale(INT), use_target_phrases(BOOL), quote_type(INT)),
    #        text_direction(INT)
    #   input_source:       0=whole book
    #                       1=current file
    #                       2=selected text
    #   output_mode:        0 = no change
    #                       1 = traditional->simplified
    #                       2 = simplified->traditional
    #                       3 = traditional->traditional
    #   input_locale:       0 = Mainland, 1 = Hong Kong, 2 = Taiwan 3 = Japan
    #   output_local:       0 = Mainland, 1 = Hong Kong, 2 = Taiwan 3 = Japan
    #   use_target_phrase:  True - Modify text to use words associated with target locale
    #   quote_type:         0 = No change, 1 = Western, 2 = East Asian
    #   text_direction:     0 = No change, 1 = Horizontal, 2 = Vertical
    #   update_punctuation  True - Modify punctuation to match text_direction
    #   bilingual_annotation False by default - optional converted primary + original below
    #   bilingual_annotation_mode 'full'|'changed'

    # Set up default values
    input_source = 0            # Whole book
    output_mode = 0             # None
    input_locale = 0            # Mainland
    output_locale = 0           # Mainland
    use_target_phrase = False
    quote_type = 0              # No change
    text_direction = 0          # No change
    update_punctuation = False  # No change

    # Get some of the criteria from the current saved preferences or default value
    # The preference set is updated every time the user dialog is closed
    prefs = getPrefs()

    punc_dict = {}
    punc_regex = None
    omits = prefs.get('punc_omits', PUNC_OMITS)

    if args.punctuation_opt and (args.text_dir_opt != 'none') and (len(omits) != len(_h2v_master_dict.keys())):
        # copy the master conversion dictionary
        h2v = _h2v_master_dict

        # remove unwanted conversions; these are stored in prefs
        for x in omits:
            del h2v[x]
        h2v_dict_regex = re.compile("(%s)" % "|".join(map(re.escape, h2v.keys())))

        # Vertical full width characters to their Horizontal presentation forms lookup
        v2h = {v: k for k, v in h2v.items()}
        v2h_dict_regex = re.compile("(%s)" % "|".join(map(re.escape, v2h.keys())))

        if args.text_dir_opt == 'h':
            punc_dict = v2h
            punc_regex = v2h_dict_regex
        elif args.text_dir_opt == 'v':
            punc_dict = h2v
            punc_regex = h2v_dict_regex

    if args.direction_opt == 't2s':
        output_mode = 1
    elif args.direction_opt == 's2t':
        output_mode = 2
    elif args.direction_opt == 't2t':
        output_mode = 3

    if args.orig_opt == 'hk':
        input_locale = 1
    elif args.orig_opt == 'tw':
        input_locale = 2
    elif args.orig_opt == 'jp':
        input_locale = 3

    if args.dest_opt == 'hk':
        output_locale = 1
    elif args.dest_opt == 'tw':
        output_locale = 2
    elif args.dest_opt == 'jp':
        output_locale = 3

    use_target_phrase = args.phrase_opt

    if args.quote_type_opt == 'w':
        quote_type = 1
    elif args.quote_type_opt == 'e':
        quote_type = 2

    if args.text_dir_opt == 'h':
        text_direction = 1
    elif args.text_dir_opt == 'v':
        text_direction = 2

    criteria = (
        input_source, output_mode, input_locale,
        output_locale, use_target_phrase, quote_type,
        text_direction, update_punctuation, punc_dict, punc_regex,
        bool(prefs.get('enable_vision_ocr_enhancement', False))
        and is_vision_ocr_supported()
        and not bool(prefs.get('remove_image_files', False)),
        bool(prefs.get('include_metadata', True)),
        bool(getattr(args, 'bilingual_opt', False)),
        bool(getattr(args, 'jieba_opt', False)),
        bool(getattr(args, 'force_pivot_opt', False)),
        False,
        normalize_cjk_font_policy(prefs.get('cjk_font_policy', 'keep')),
        normalize_bilingual_mode(getattr(args, 'bilingual_mode_opt', 'full')),
        bool(prefs.get('store_conversion_info_in_comments', True)),
        bool(prefs.get('remove_embedded_fonts', False)),
        bool(prefs.get('remove_image_files', False)),
        SUFFIX_TIMESTAMP_OFF,
        bool(getattr(args, 'mediawiki_opt', False)),
        bool(prefs.get('use_conversion_date', True)),
        bool(prefs.get('remove_leading_spaces', False)),
        bool(prefs.get('add_paragraph_gap', False)))

    return criteria

def count_container_progress_units(container, criteria):
    """
    Work units for one book (used as progress total within cli_process_files).
    Metadata, orientation, each HTML file, one polish step, each OCR image.
    """
    units = 0
    if criteria[CONVERSION_TYPE] != 0 and criteria[INCLUDE_METADATA]:
        units += 1
    if criteria[OUTPUT_ORIENTATION] != 0:
        units += 1
    html_count = sum(1 for _n, mt in container.mime_map.items() if mt in OEB_DOCS)
    units += html_count
    units += 1  # bilingual CSS + CJK font policy (combined polish step)
    remove_images = (
        len(criteria) > REMOVE_IMAGE_FILES and criteria[REMOVE_IMAGE_FILES])
    if (criteria[ENABLE_VISION_OCR] and is_vision_ocr_supported()
            and not remove_images):
        units += sum(
            1 for _n, mt in container.mime_map.items()
            if (mt or '').startswith('image/'))
    if ((len(criteria) > REMOVE_EMBEDDED_FONTS and criteria[REMOVE_EMBEDDED_FONTS])
            or remove_images):
        units += 1  # resource stripping polish step
    return max(1, units)


def estimate_library_book_progress_units(image_count, ocr_enabled):
    """Rough units before the container is opened (placeholder for remaining books)."""
    images = max(0, int(image_count or 0)) if ocr_enabled else 0
    return max(1, images) + 8


def _criteria_flag(criteria, index):
    return bool(
        criteria is not None
        and len(criteria) > index
        and criteria[index])


def _mediawiki_post_pass_ran(converter):
    """True only when the local MediaWiki zhconv pass is actually attached."""
    getter = getattr(converter, 'get_post_convert_label', None)
    if getter is None:
        return False
    return bool(getter())


def _layout_notes_for_log(
        criteria, parser, paragraph_gap, fonts_removed, images_removed, converter=None):
    """Facts for the processing log. Only steps that ran are recorded."""
    converting = criteria[CONVERSION_TYPE] != 0
    cjk_policy = criteria[CJK_FONT_POLICY] if len(criteria) > CJK_FONT_POLICY else 'keep'
    return {
        'leading_spaces': (
            int(getattr(parser, 'leading_space_hits', 0) or 0)
            if _criteria_flag(criteria, REMOVE_LEADING_SPACES)
            else None),
        'paragraph_gap': paragraph_gap,
        'fonts_removed': int(fonts_removed or 0) if _criteria_flag(criteria, REMOVE_EMBEDDED_FONTS) else None,
        'images_removed': int(images_removed or 0) if _criteria_flag(criteria, REMOVE_IMAGE_FILES) else None,
        'bilingual': bool(converting and criteria[BILINGUAL_ANNOTATION]),
        'quotation': criteria[QUOTATION_TYPE] if converting and criteria[QUOTATION_TYPE] else 0,
        'orientation': criteria[OUTPUT_ORIENTATION] if criteria[OUTPUT_ORIENTATION] else 0,
        'punctuation': bool(converting and criteria[UPDATE_PUNCTUATION]),
        'cjk_font': cjk_policy if converting and cjk_policy and cjk_policy != 'keep' else '',
        'mediawiki': bool(converting and _mediawiki_post_pass_ran(converter)),
        'phrases': bool(converting and criteria[USE_TARGET_PHRASES]),
        'metadata': bool(converting and criteria[INCLUDE_METADATA]),
        'jieba': bool(converting and _criteria_flag(criteria, USE_JIEBA_SEGMENTATION)),
        'ocr': bool(
            converting
            and criteria[ENABLE_VISION_OCR]
            and not _criteria_flag(criteria, REMOVE_IMAGE_FILES)),
    }


def apply_paragraph_gap_if_enabled(container, criteria, changed_files):
    """Add a small paragraph gap when that option is on.

    Returns 'added', 'kept' (already spaced, so nothing new), or 'off'.
    """
    if (len(criteria) <= ADD_PARAGRAPH_GAP
            or not criteria[ADD_PARAGRAPH_GAP]):
        return 'off'
    from calibre_plugins.chinese_text_conversion.resources.paragraph_gap import (
        ensure_paragraph_gap)
    if ensure_paragraph_gap(container, changed_files):
        return 'added'
    return 'kept'


def cli_process_files(criteria, container, converter, parser, progress_callback=None):
    global _LAST_OCR_PREVIEW_SAMPLES
    global _LAST_OCR_SUMMARY_STATS
    _LAST_OCR_PREVIEW_SAMPLES = []
    _LAST_OCR_SUMMARY_STATS = None
    lang = get_language_code(criteria)
    if lang != "None":
        language = 'lang=\"' + lang + '\"'
        parser.setLanguageAttribute(language)
    else:
        parser.setLanguageAttribute(None)

    local_total = count_container_progress_units(container, criteria)
    local_done = [0]

    def report(detail=''):
        if progress_callback is None:
            return
        progress_callback(
            min(local_done[0], local_total),
            local_total,
            detail or '')

    def bump(detail=''):
        local_done[0] += 1
        report(detail)

    report(_('Progress stage starting'))
    parser.leading_space_hits = 0

    # Cover the entire book
    # Set metadata and Table of Contents (TOC)
    changed_files = []
    if criteria[CONVERSION_TYPE] != 0 and criteria[INCLUDE_METADATA]:
        set_metadata_toc(container, lang, criteria, changed_files, converter)
        bump(_('Progress stage metadata'))

    # Set text orientation
    if criteria[OUTPUT_ORIENTATION] != 0:
        set_flow_direction(container, criteria, changed_files, converter)
        bump(_('Progress stage orientation'))

    # Cover the text
    file_list = [i[0] for i in container.mime_map.items() if i[1] in OEB_DOCS]
    html_total = len(file_list)
    for index, name in enumerate(file_list, start=1):
        data = container.raw_data(name)
        htmlstr = parser.processText(data, criteria)
        if htmlstr != data:
            container.dirty(name)
            container.open(name, 'w').write(htmlstr)
            changed_files.append(name)
        bump(_('Progress stage html').format(index, html_total))

    if criteria[BILINGUAL_ANNOTATION] and criteria[CONVERSION_TYPE] != 0:
        ensure_bilingual_annotation_css(container, changed_files)

    apply_cjk_font_policy(container, criteria, changed_files, CJK_FONT_POLICY)
    paragraph_gap = apply_paragraph_gap_if_enabled(
        container, criteria, changed_files)
    bump(_('Progress stage polish'))

    ocr_base = local_done[0]
    remove_images = (
        len(criteria) > REMOVE_IMAGE_FILES and criteria[REMOVE_IMAGE_FILES])
    image_files = [
        name for name, mt in container.mime_map.items()
        if (mt or '').startswith('image/')]
    image_total = (
        len(image_files)
        if (criteria[ENABLE_VISION_OCR] and is_vision_ocr_supported()
            and not remove_images)
        else 0)

    def on_ocr_progress(current, _book_total, image_name):
        # Map OCR image count onto the shared local progress scale.
        done = ocr_base + min(int(current or 0), image_total)
        local_done[0] = done
        detail = _('OCR progress status').format(
            min(int(current or 0), image_total), image_total)
        if image_name:
            detail = '{} · {}'.format(detail, image_name)
        report(detail)

    ocr_changed_files, ocr_samples, ocr_stats = maybe_enrich_images_with_vision_ocr(
        container, criteria, converter,
        progress_callback=on_ocr_progress if image_total else None)
    _LAST_OCR_PREVIEW_SAMPLES = list(ocr_samples)
    _LAST_OCR_SUMMARY_STATS = dict(ocr_stats or {})
    for changed_name in ocr_changed_files:
        if changed_name not in changed_files:
            changed_files.append(changed_name)

    from calibre_plugins.chinese_text_conversion.resources.strip_resources import (
        apply_resource_stripping,
    )
    if apply_resource_stripping(container, criteria, changed_files):
        bump(_('Progress stage lighter output'))
    elif ((len(criteria) > REMOVE_EMBEDDED_FONTS and criteria[REMOVE_EMBEDDED_FONTS])
            or remove_images):
        bump(_('Progress stage lighter output'))
    from calibre_plugins.chinese_text_conversion.resources.strip_resources import (
        last_resource_strip_result,
    )
    strip_result = last_resource_strip_result()
    parser.layout_notes = _layout_notes_for_log(
        criteria, parser,
        paragraph_gap=paragraph_gap,
        fonts_removed=strip_result.get('fonts_removed', 0),
        images_removed=strip_result.get('images_removed', 0),
        converter=converter)

    # Ensure bar reaches 100% for this book even if some OCR images were cached.
    local_done[0] = local_total
    report(_('Progress stage complete'))

    return(changed_files)

def print_conversion_info(args, file_set, version, configuration_filename):
    print('')
    print(_('Plugin version: ') + str(version[0]) + '.' + str(version[1]) + '.' + str(version[2]))
    if args.direction_opt != 'none':
        print(_('Configuration file: '), configuration_filename)
    print(_('Output direction: '), end="")
    if args.direction_opt == 'none':
        print(_('No change'))
    elif args.direction_opt == 't2s':
        print(_('Traditional->Simplified'))
    elif args.direction_opt == 's2t':
        print(_('Simplified->Traditional'))
    else:
        print(_('Traditional->Traditional'))
    if args.direction_opt != 'none':
        print(_('Input locale: ') + args.orig_opt.upper())
        print(_('Output locale: ') + args.dest_opt.upper())
        print(_('Use destination phrases: ') + str(args.phrase_opt))
        print(_('Bilingual annotation: ') + str(args.bilingual_opt))
        if args.bilingual_opt:
            print(_('Bilingual original mode: {0}').format(
                getattr(args, 'bilingual_mode_opt', 'full')))
        print(_('Forced pivot conversion: {0}').format(
            str(bool(getattr(args, 'force_pivot_opt', False)))))

    print(_('Quotation Mark Style: '), end="")
    if args.quote_type_opt == 'no_change':
        print(_('No Change'))
    elif args.quote_type_opt == 'w':
        print(_('Western'))
    else:
        print(_('East Asian'))

    print(_('Text direction: '), end="")
    if args.text_dir_opt == 'no_change':
        print('No Change')
    elif args.text_dir_opt == 'h':
        print(_('Horizontal'))
        print(_('Update punctuation to match text direction: ') + str(args.punctuation_opt))
    else:
        print (_('Vertical'))
        print(_('Update punctuation to match text direction: ') + str(args.punctuation_opt))

    if args.outdir_opt == None and args.append_suffix_opt == '':
        print(_('Output directory: Overwrite existing file'))
    elif args.outdir_opt == None:
        print(_('Output directory: Same directory as input file'))
    else:
        print(_('Output directory: ') + args.outdir_opt)
    print(_('Output file basename suffix: ') + args.append_suffix_opt)
    print(len(file_set), _(' File(s) will be converted:'))
    for filename in file_set:
        print('   ' + filename)
    print('')

def main(argv, plugin_version, usage=None):
    import argparse
    import glob

    apply_ui_language_from_prefs(getPrefs())

    converter = OpenCC(get_resource_file)

    # Create the HTML parser and pass in the converter
    html_parser = HTML_TextProcessor(converter)

    criteria = None

    list_of_locales = ['cn', 'hk', 'tw', 'jp']
    list_of_directions = ['t2s', 's2t', 't2t', 'none']
    quotation_types = ['w', 'e', 'no_change']
    text_directions = ['h', 'v', 'no_change']

    parser = argparse.ArgumentParser(description=_(
        'Convert Chinese characters between traditional/simplified types and/or change text style.\n'
        'Generally run as: calibre-debug --run-plugin "Chinese Conversion · 简繁转换" -- [options] ebook-filepath\n'
        'Plugin Version: ') + str(plugin_version[0]) + '.' + str(plugin_version[1]) + '.' + str(plugin_version[2]))
    parser.add_argument('-il', '--input-locale', dest='orig_opt', default='cn',
                        help=_('Set to the ebook origin locale if known (Default: cn)'), choices=list_of_locales)
    parser.add_argument('-ol', '--output-locale', dest='dest_opt', default='cn',
                        help=_('Set to the ebook target locale (Default: cn)'), choices=list_of_locales)
    parser.add_argument('-d', '--direction', dest='direction_opt', default='none',
                        help=_('Set to the ebook conversion direction (Default: none)'), choices=list_of_directions)
    parser.add_argument('-p', '--phrase_convert', dest='phrase_opt', help=_('Convert phrases to target locale versions (Default: False)'),
                        action='store_true')
    parser.add_argument('-j', '--jieba', dest='jieba_opt',
                        help=_('Use Jieba segmentation before OpenCC conversion (Default: False)'),
                        action='store_true')
    parser.add_argument('-mw', '--mediawiki', dest='mediawiki_opt',
                        help=_('Apply MediaWiki post-processing after OpenCC (Default: False)'),
                        action='store_true')
    parser.add_argument('-ba', '--bilingual-annotation', dest='bilingual_opt',
                        help=_('Keep original text with converted forms as bilingual annotations (Default: False)'),
                        action='store_true')
    parser.add_argument('--bilingual-mode', dest='bilingual_mode_opt', default='full',
                        help=_('Bilingual original mode: full or changed (Default: full)'),
                        choices=['full', 'changed'])
    parser.add_argument('--force-pivot', dest='force_pivot_opt',
                        help=_('Force coverage-first conversion through a Simplified pivot (requires --bilingual-annotation)'),
                        action='store_true')

    parser.add_argument('-qt', '--quotation-type', dest='quote_type_opt', default='no_change',
                        help=_('Set to Western or East Asian (Default: no_change)'), choices=quotation_types)
    parser.add_argument('-td', '--text-direction', dest='text_dir_opt', default='no_change',
                        help=_('Set to the ebook origin locale if known (Default: no_change)'), choices=text_directions)

    parser.add_argument('-up', '--update_punctuation', dest='punctuation_opt', help=_('Update punctuation to match direction change (Default: False)'),
                        action='store_true')

    parser.add_argument('-v', '--verbose', dest='verbose_opt', help=_('Print out details as the conversion progresses (Default: False)'),
                        action='store_true')
    parser.add_argument('-t', '--test', dest='test_opt', help=_('Run conversion operations without saving results (Default: False)'),
                        action='store_true')
    parser.add_argument('-q', '--quiet', dest='quiet_opt', help=_('Do not print anything, ignore warnings - this option overrides the -s option (Default: False)'),
                        action='store_true')
    parser.add_argument('-od', '--output-dir', dest='outdir_opt',
                        help=_('Set to the ebook output file directory (Default: overwrite existing ebook file)'))
    parser.add_argument('-a', '--append_suffix', dest='append_suffix_opt', default='',
                        help=_('Append a suffix to the output file basename (Default: )'))
    parser.add_argument('-f', '--force', dest='force_opt', help=_('Force processing by ignoring warnings (e.g. allow overwriting files with no prompt)'),
                        action='store_true')
    parser.add_argument('-s', '--show', dest='show_opt', help=_('Show the settings based on user cmdline options and exit (Default: False)'),
                        action='store_true')
    parser.add_argument('ebookFiles', metavar='ebook-filepath', nargs='+',
                        help=_('One or more epub and/or azw3 ebook filepaths - UNIX style wildcards accepted'))

    args = parser.parse_args(argv)

    #Pull out the list of ebooks
    file_set = set()

    if args.outdir_opt == None:
        output_dir = None

    else:
        dir_list = glob.glob(args.outdir_opt)
        if len(dir_list) == 0:
            if not args.quiet_opt:
                print(_('Output directory not found'))
            return(1)
        elif len(dir_list) > 1:
            if not args.quiet_opt:
                print(_('Multiple output directory not found - only one allowed:'))
                for dir in dir_list:
                    print(dir)
            return(1)
        else:
            output_dir = os.path.abspath(dir_list[0])
            if not os.path.isdir(output_dir):
                if not args.quiet_opt:
                    print(_('Output directory not a directory'))
                return(1)

    for filespec in args.ebookFiles:
        #Get a list of files
        file_list = glob.glob(filespec)
        for filename in file_list:
            #Discard any non-files
            if not os.path.isfile(filename):
                if not args.quiet_opt:
                    print(_('Discarding - Not a file: ') + filename)
                continue
            #Discard any files not ending in ebook
            if not filename.lower().endswith(".epub") and not filename.lower().endswith(".azw3"):
                if not args.quiet_opt:
                    print(_("Discarding - Does not end in '.epub' or '.azw3': ") + filename)
                continue
            #Add filename to set
            file_set.add(filename)

    #Determine the conversion criteria tuple values
    criteria = cli_get_criteria(args)
    if (getattr(args, 'force_pivot_opt', False)
            and (args.direction_opt != 's2t' or not args.bilingual_opt)):
        parser.error(_(
            '--force-pivot requires --direction s2t and --bilingual-annotation'))

    #set convertor properties
    conversion = get_configuration(criteria)
    if conversion == 'unsupported_conversion':
        if not args.quiet_opt:
            print_conversion_info(args, file_set, plugin_version, '??')
            print(_('The input/output/direction combination selected is not supported.\n Please use a different input/output/direction combination'))
        return(1)
    elif conversion == 'no_conversion':
        if args.verbose_opt and not args.quiet_opt:
            print(_('No hanzi conversion'))
        converter.set_conversion(conversion)
    else:
        if args.verbose_opt and not args.quiet_opt:
            print(_('Using opencc-python conversion configuration file: ') + conversion + '.json')
        converter.set_conversion(conversion)
        apply_converter_segmentation(
            converter, criteria, verbose=bool(args.verbose_opt and not args.quiet_opt))
        apply_converter_force_pivot(
            converter, criteria, verbose=bool(args.verbose_opt and not args.quiet_opt))
        apply_converter_mediawiki_zhconv(
            converter, criteria, verbose=bool(args.verbose_opt and not args.quiet_opt))
##        converter.clear_counts()

    #Print out the conversion info
    if not args.quiet_opt:
        print_conversion_info(args, file_set, plugin_version, conversion + '.json')

    #If show option given, exit after displaying settings
    if args.show_opt:
        return(0)

    if (args.outdir_opt == None) and args.append_suffix_opt == '':
        if not args.force_opt:
            response = str(input(_('No output directory specified, original ebook file will be overwritten. Is this OK? [N] or Y: '))).lower().strip()
            if (len(response)) > 0 and (response[0] == 'y'):
                pass
            else:
                print(_('Exiting without changes'))
                return(0)

    if len(file_set) == 0:
        if not args.quiet_opt:
            print(_('No ebook files specified!'))
            return(0)

    #Loop through the filenames
    for filename in file_set:
        #Print out the current operation
        if not args.quiet_opt:
            print(_('Converting ebook: ') + os.path.basename(filename + ' .... '), end="")
        #Create a Container object from the file
        container = get_container(filename)
        #Update the container
        converter.clear_replacement_counts()
        changed_files = cli_process_files(criteria, container, converter, html_parser)
        if (len(changed_files) > 0) and not args.quiet_opt:
            print(_('Changed'))
            if args.verbose_opt:
                for changed_file_name in changed_files:
                    print('   ' + changed_file_name)
        else:
            if not args.quiet_opt:
                print(_('Unchanged - No file written'))
        if not args.quiet_opt:
            from calibre_plugins.chinese_text_conversion.library_flow import (
                format_conversion_diagnostics_log,
            )
            diagnostic_log = format_conversion_diagnostics_log(converter)
            if diagnostic_log:
                print(diagnostic_log)
        #if changes, save the container as an ebook file with a name based on the conversion criteria
        if len(changed_files) > 0:
            if (args.outdir_opt == None) and (args.append_suffix_opt == ''):
                if not args.quiet_opt:
                    print(_('   Overwriting file with changes: ') + filename, end="")
                    if  args.test_opt:
                        print(_('   --- TEST MODE - No Changes Written'))
                    else:
                        print('')
                if not args.test_opt:
                    container.commit()
            else:
                #Create absolute path to filename. Earlier code already verified that it ends in '.epub' or '.azw3'
                file_path_portion, file_name_portion = os.path.split(filename)
                adjusted_file_name = file_name_portion[:-5] + args.append_suffix_opt + file_name_portion[-5:]
                if args.outdir_opt != None:
                    output_path = os.path.join(output_dir, adjusted_file_name)
                else:
                    output_path = os.path.join(file_path_portion, adjusted_file_name)
                if not args.quiet_opt:
                    print(_('   Saving file to: ') + output_path, end="")
                    if  args.test_opt:
                        print(_('   --- TEST MODE - No Changes Written'))
                    else:
                        print('')
                if not args.test_opt:
                    container.commit(outpath=output_path)

    return(0)



if __name__ == "__main__":
    main(sys.argv[1:])

