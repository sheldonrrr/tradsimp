# -*- coding: utf-8 -*-

__license__   = 'GPL v3'

import os, re

try:
    from qt.core import (Qt, QUrl, QEvent, QTimer, QIcon, QStyle, QVBoxLayout, QLabel, QComboBox, QApplication, QSizePolicy,
                  QGroupBox, QButtonGroup, QRadioButton, QDialogButtonBox, QHBoxLayout,
                  QProgressDialog, QSize, QDialog, QCheckBox, QSpinBox, QScrollArea, QWidget,
                  QPushButton, QPlainTextEdit, QProgressBar, QObject, QThread, pyqtSignal, pyqtSlot,
                  QListWidget, QListWidgetItem, QAbstractItemView, QTableWidget,
                  QTableWidgetItem, QLineEdit, QCompleter, QHeaderView, QStringListModel,
                  QTextCursor, QBrush, QColor, QPixmap)
except ImportError:
    from PyQt5.Qt import (Qt, QIcon, QStyle, QVBoxLayout, QLabel, QComboBox, QApplication, QSizePolicy,
                          QGroupBox, QButtonGroup, QRadioButton, QDialogButtonBox, QHBoxLayout,
                          QProgressDialog, QSize, QDialog, QCheckBox, QSpinBox, QScrollArea, QWidget,
                          QPushButton, QPlainTextEdit, QProgressBar, QListWidget, QListWidgetItem,
                          QAbstractItemView, QTableWidget, QTableWidgetItem, QLineEdit,
                          QCompleter, QHeaderView, QTextCursor, QBrush, QColor, QPixmap)
    from PyQt5.QtCore import QUrl, QEvent, QTimer, QObject, QThread, pyqtSignal, pyqtSlot, QStringListModel

from calibre.utils.config import config_dir

from calibre.gui2 import open_url
from calibre.gui2.tweak_book.widgets import Dialog
from calibre_plugins.chinese_text_conversion.notices import (
    ask_confirm, show_notice, show_problem)

from calibre_plugins.chinese_text_conversion import (
    PLUGIN_ABOUT_LAST_UPDATED, PLUGIN_VERSION, PLUGIN_RELEASE_THREAD_URL)
from calibre_plugins.chinese_text_conversion.i18n import (
    _, apply_ui_language_from_prefs, detect_calibre_ui_language,
    get_ui_language, normalize_ui_language, set_ui_language, ui_language_combo_items,
    UI_LANG_EN, UI_LANG_ZH_CN, UI_LANG_ZH_TW, UI_LANG_ZH_HK, TRADITIONAL_UI_LANGS,
)
from calibre_plugins.chinese_text_conversion.ui_style import (
    HELP_TEXT_INDENT,
    apply_dialog_stylesheet, apply_text_direction_icons,
    attach_comment_line_highlighter, configure_form_label, configure_layout,
    build_about_identity, build_example_preview_card, build_radio_group,
    build_section_group, build_text_direction_tiles, help_text_row,
    make_section_divider, polish_scroll_area, style_help_label, style_recommend_card,
    style_subheading_label,
)
from calibre_plugins.chinese_text_conversion.ocr_compat import is_vision_ocr_supported
from calibre_plugins.chinese_text_conversion.resources.cjk_fonts import (
    CJK_FONT_POLICY_KEEP, CJK_FONT_POLICY_SANS, CJK_FONT_POLICY_SERIF,
    format_cjk_font_policy_help, normalize_cjk_font_policy,
    scan_book_fonts_from_path,
)
from calibre_plugins.chinese_text_conversion.resources.script_detect import (
    HORIZONTAL as WRITING_HORIZONTAL,
    SIMPLIFIED as SCRIPT_SIMPLIFIED,
    TRADITIONAL as SCRIPT_TRADITIONAL,
    VERTICAL as WRITING_VERTICAL,
    inspect_book,
)
from calibre_plugins.chinese_text_conversion.resources.bilingual import (
    BILINGUAL_MODE_CHANGED, BILINGUAL_MODE_FULL, normalize_bilingual_mode,
)
from calibre_plugins.chinese_text_conversion.library_flow import (
    SUFFIX_TIMESTAMP_COMPACT, SUFFIX_TIMESTAMP_DEFAULT, SUFFIX_TIMESTAMP_ISO,
    SUFFIX_TIMESTAMP_NO_SECONDS, SUFFIX_TIMESTAMP_OFF,
    confirm_and_open_release_notes, format_opencc_dict_version_label,
    plugin_whats_new_url,
    format_log_note, normalize_suffix_timestamp_format,
    preview_conversion_info_comment_text,
    suffix_timestamp_enabled, title_suffix_target_label,
)
from calibre_plugins.chinese_text_conversion.zhconvert_api import (
    ZHCONVERT_CONVERTERS, ZHCONVERT_MAX_INPUT_BYTES, ZHCONVERT_MODE_EXAMPLES,
    ZHCONVERT_SITE_URL, ZhConvertError, convert_text as zhconvert_text,
)

'''
ConversionDialog
The conversion dialog asks/displays the following:
    -Which direction of conversion is desired (i.e. Traditional->Simplified, Simplified->Traditional, or Traditional->Traditional)
    -If converting from Traditional, what country style is the source of the text (Hong Kong, Mainland, or Taiwan)
    -If converting to Traditional, what country style is desired (Hong Kong, Mainland, or Taiwan)
    -What text should be converted (the currently entire book, current file or selected text)

The chosen settings are saved between program starts.

Note: This code is based on the Calibre plugin Diap's Editing Toolbag
'''


# Default size when no saved geometry (library conversion wizard)
LIBRARY_CONVERSION_DIALOG_SIZE = QSize(760, 760)
LIBRARY_STATUS_DIALOG_SIZE = QSize(720, 680)
ABOUT_DIALOG_SIZE = QSize(620, 1120)
ABOUT_DIALOG_FIRST_RUN_SIZE = QSize(620, 560)
ZHCONVERT_DIALOG_SIZE = QSize(760, 720)
DICT_MANAGER_DIALOG_SIZE = QSize(860, 640)
SEARCH_RESULTS_NAME = '__search_results__'
# Keep the window frame above the Dock and below the menu bar.
SCREEN_FIT_MARGIN = 12
SCREEN_FIT_TITLE_BAR = 28


def fit_dialog_to_available_screen(dialog):
    '''Shrink and move a dialog so its frame stays inside the usable screen.'''
    screen = None
    try:
        screen = dialog.screen()
    except Exception:
        screen = None
    if screen is None:
        screen = QApplication.primaryScreen()
    if screen is None:
        return
    avail = screen.availableGeometry()
    frame = dialog.frameGeometry()
    client = dialog.geometry()
    extra_w = max(0, frame.width() - client.width())
    extra_h = max(0, frame.height() - client.height())
    if extra_h <= 0:
        extra_h = SCREEN_FIT_TITLE_BAR
    max_w = max(360, avail.width() - extra_w - SCREEN_FIT_MARGIN * 2)
    max_h = max(320, avail.height() - extra_h - SCREEN_FIT_MARGIN * 2)
    min_w = min(dialog.minimumWidth(), max_w)
    min_h = min(dialog.minimumHeight(), max_h)
    if min_w != dialog.minimumWidth() or min_h != dialog.minimumHeight():
        dialog.setMinimumSize(min_w, min_h)
    new_w = min(dialog.width(), max_w)
    new_h = min(dialog.height(), max_h)
    if new_w != dialog.width() or new_h != dialog.height():
        dialog.resize(new_w, new_h)
    frame = dialog.frameGeometry()
    x = frame.x()
    y = frame.y()
    right_limit = avail.right() - SCREEN_FIT_MARGIN
    bottom_limit = avail.bottom() - SCREEN_FIT_MARGIN
    if frame.right() > right_limit:
        x = right_limit - frame.width() + 1
    if frame.bottom() > bottom_limit:
        y = bottom_limit - frame.height() + 1
    if x < avail.left() + SCREEN_FIT_MARGIN:
        x = avail.left() + SCREEN_FIT_MARGIN
    if y < avail.top() + SCREEN_FIT_MARGIN:
        y = avail.top() + SCREEN_FIT_MARGIN
    if x != frame.x() or y != frame.y():
        dialog.move(dialog.x() + (x - frame.x()), dialog.y() + (y - frame.y()))


def schedule_dialog_screen_fit(dialog):
    fit_dialog_to_available_screen(dialog)
    QTimer.singleShot(0, lambda: fit_dialog_to_available_screen(dialog))

NOWTINY_SITE_URL = 'https://www.nowtiny.xyz/en'
IOS_APP_STORE_URL = (
    'https://apps.apple.com/us/app/trad-simp-chinese-conversion/id6801521061')
# US store links, so the page does not follow the UI language into another region.
# Introductions match the one-line summaries on nowtiny.xyz.
LOVELETTER_APP_STORE_URL = 'https://apps.apple.com/us/app/id6761346980'
STICKER_CAL_APP_STORE_URL = 'https://apps.apple.com/us/app/id6819140989'
SILLYCARD_APP_STORE_URL = 'https://apps.apple.com/us/app/id6761961303'
CHURCHILL_CARDS_APP_STORE_URL = (
    'https://apps.apple.com/us/app/churchill-cards/id6839167415')
WHAT_IS_THIS_CALLED_APP_STORE_URL = (
    'https://apps.apple.com/us/app/what-is-this-called/id6844370763')
BREAKTODO_APP_STORE_URL = (
    'https://apps.apple.com/us/app/breaktodo-ai-拆分任务-adhd-必备/id6761316720')
NOWTINY_OTHER_APPS = (
    (
        'About recommendation iOS title',
        'About recommendation iOS desc',
        IOS_APP_STORE_URL,
    ),
    (
        'About recommendation LoveLetter title',
        'About recommendation LoveLetter desc',
        LOVELETTER_APP_STORE_URL,
    ),
    (
        'About recommendation Sticker Cal title',
        'About recommendation Sticker Cal desc',
        STICKER_CAL_APP_STORE_URL,
    ),
    (
        'About recommendation Sillycard title',
        'About recommendation Sillycard desc',
        SILLYCARD_APP_STORE_URL,
    ),
    (
        'About recommendation Churchill Cards title',
        'About recommendation Churchill Cards desc',
        CHURCHILL_CARDS_APP_STORE_URL,
    ),
    (
        'About recommendation What is this called title',
        'About recommendation What is this called desc',
        WHAT_IS_THIS_CALLED_APP_STORE_URL,
    ),
    (
        'About recommendation BreakTodo title',
        'About recommendation BreakTodo desc',
        BREAKTODO_APP_STORE_URL,
    ),
)
NOWTINY_PLUGIN_MARKDOWN_URL = 'https://nowtiny.xyz/about_calibre-markdown/'
NOWTINY_PLUGIN_ASKAI_URL = 'https://nowtiny.xyz/about_calibre-ask-ai/'
NOWTINY_PLUGIN_SIMPLE_GOAL_URL = 'https://nowtiny.xyz/about_simple-goal/'
BOOKTOAST_PLUGIN_URL = 'https://nowtiny.xyz/about_booktoast/'
EBBINGHAUS_PLUGIN_URL = 'https://nowtiny.xyz/about_ebbinghaus/'
EBBINGHAUS_BANNER_RESOURCE = 'images/EbbinghausBanner.jpg'
EBBINGHAUS_BANNER_WIDTH = 300
EBBINGHAUS_BANNER_HEIGHT = 100
EBBINGHAUS_CARD_SEEN_PREF = 'about_ebbinghaus_card_seen'
NO_UPDATES_PLUGIN_URL = 'https://nowtiny.xyz/about_no-update/'
PAGELOOK_PLUGIN_URL = 'https://nowtiny.xyz/about_layout/'
XIAOHONGSHU_FEEDBACK_URL = 'http://xhslink.com/o/hdgQctdOte'

# Cached OpenCC character markers for 简/繁 detection in symbol examples.
_SCRIPT_MARKER_SETS = None


def _load_opencc_char_map(dict_name):
    '''Load an OpenCC character dictionary as {source: target_string}.'''
    raw = None
    try:
        raw = get_resources(  # noqa: F821 — injected by Calibre
            'resources/opencc_python/dictionary/' + dict_name)
    except Exception:
        raw = None
    if not raw:
        path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            'resources', 'opencc_python', 'dictionary', dict_name)
        try:
            with open(path, 'rb') as fh:
                raw = fh.read()
        except Exception:
            return {}
    if isinstance(raw, bytes):
        raw = raw.decode('utf-8', 'replace')
    mapping = {}
    for line in raw.splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        parts = line.split('\t')
        if len(parts) < 2 or not parts[0]:
            continue
        mapping[parts[0]] = parts[1]
    return mapping


def _script_marker_char_sets():
    '''Traditional-only / simplified-only chars from OpenCC STCharacters.

    Mirrors OpenCC._record_mixed_input_diagnostics: values of STCharacters
    that are not also keys are treated as traditional-only markers; keys are
    simplified markers.
    '''
    global _SCRIPT_MARKER_SETS
    if _SCRIPT_MARKER_SETS is not None:
        return _SCRIPT_MARKER_SETS
    st_map = _load_opencc_char_map('STCharacters.txt')
    if not st_map:
        _SCRIPT_MARKER_SETS = (frozenset(), frozenset())
        return _SCRIPT_MARKER_SETS
    simp_only = frozenset(st_map)
    trad_only = set()
    for value in st_map.values():
        trad_only.update(value.split(' '))
    trad_only.difference_update(simp_only)
    _SCRIPT_MARKER_SETS = (frozenset(trad_only), simp_only)
    return _SCRIPT_MARKER_SETS


class NoWheelComboBox(QComboBox):
    '''Let scroll pages move normally instead of changing combo values on hover.'''

    def wheelEvent(self, event):
        if self.view().isVisible():
            return super().wheelEvent(event)
        event.ignore()


def _qt_case_insensitive():
    value = getattr(Qt, 'CaseInsensitive', None)
    if value is not None:
        return value
    return Qt.CaseSensitivity.CaseInsensitive


def _qt_match_contains():
    value = getattr(Qt, 'MatchContains', None)
    if value is not None:
        return value
    flags = getattr(Qt, 'MatchFlag', None)
    return getattr(flags, 'MatchContains', None) if flags is not None else None


def _qt_header_resize_to_contents():
    value = getattr(QHeaderView, 'ResizeToContents', None)
    if value is not None:
        return value
    mode = getattr(QHeaderView, 'ResizeMode', None)
    return getattr(mode, 'ResizeToContents', None) if mode is not None else None


def _qt_header_stretch():
    value = getattr(QHeaderView, 'Stretch', None)
    if value is not None:
        return value
    mode = getattr(QHeaderView, 'ResizeMode', None)
    return getattr(mode, 'Stretch', None) if mode is not None else None


_DISPLAY_CODE_RE = re.compile(
    r'^(.) U\+([0-9A-Fa-f]{4,6})(.*)$')


def unicode_char_label(text):
    '''Show a single character with its Unicode code, such as 駱 U+99F1.'''
    value = text or ''
    if len(value) == 1:
        return '{} U+{:04X}'.format(value, ord(value))
    return value


def _annotate_dict_field(value):
    text = value or ''
    if not text:
        return text
    if ' ' in text:
        first, rest = text.split(' ', 1)
        return '{} {}'.format(unicode_char_label(first), rest)
    return unicode_char_label(text)


def _strip_dict_field(value):
    text = value or ''
    match = _DISPLAY_CODE_RE.match(text)
    if not match:
        return text
    char, _code, rest = match.group(1), match.group(2), match.group(3)
    if rest and not rest.startswith(' '):
        return text
    return char + rest


def annotate_dict_display_text(text):
    '''Add Unicode codes to single-character dictionary fields for display.'''
    raw = text or ''
    lines = []
    for line in raw.splitlines():
        if (not line.strip() or line.lstrip().startswith('#')
                or '\t' not in line):
            lines.append(line)
            continue
        source, target = line.split('\t', 1)
        lines.append('{}\t{}'.format(
            _annotate_dict_field(source), _annotate_dict_field(target)))
    result = '\n'.join(lines)
    if raw.endswith('\n'):
        result += '\n'
    return result


def strip_dict_display_codes(text):
    '''Remove display-only Unicode codes before saving or searching.'''
    raw = text or ''
    lines = []
    for line in raw.splitlines():
        if (not line.strip() or line.lstrip().startswith('#')
                or '\t' not in line):
            lines.append(line)
            continue
        source, target = line.split('\t', 1)
        lines.append('{}\t{}'.format(
            _strip_dict_field(source), _strip_dict_field(target)))
    result = '\n'.join(lines)
    if raw.endswith('\n'):
        result += '\n'
    return result


def _configure_wrap_table(table):
    table.setWordWrap(True)
    elide = getattr(Qt, 'ElideNone', None)
    if elide is None:
        elide_mode = getattr(Qt, 'TextElideMode', None)
        elide = getattr(elide_mode, 'ElideNone', None) if elide_mode else None
    if elide is not None:
        table.setTextElideMode(elide)
    header = table.horizontalHeader()
    header.sectionResized.connect(
        lambda *_args, current=table: current.resizeRowsToContents())


class ZhConvertWorker(QObject):
    succeeded = pyqtSignal(object)
    failed = pyqtSignal(object)

    def __init__(self, text, converter):
        super().__init__()
        self.text = text
        self.converter = converter

    def run(self):
        try:
            self.succeeded.emit(zhconvert_text(self.text, self.converter))
        except Exception as err:
            self.failed.emit(err)


class ZhConvertDialog(QDialog):
    '''Optional online short-text converter backed by the public ZhConvert API.'''

    def showEvent(self, event):
        super().showEvent(event)
        schedule_dialog_screen_fit(self)

    def __init__(self, parent, prefs):
        super().__init__(parent)
        self.prefs = prefs
        self._thread = None
        self._worker = None
        self._build_ui()
        apply_ui_language_from_prefs(self.prefs)
        self.apply_translations()

    def _build_ui(self):
        self.setMinimumSize(QSize(680, 620))
        self.resize(ZHCONVERT_DIALOG_SIZE)
        layout = QVBoxLayout(self)
        configure_layout(layout, 'dialog')
        layout.setSpacing(12)

        self.intro_label = QLabel()
        self.intro_label.setWordWrap(True)
        style_help_label(self.intro_label)
        layout.addWidget(self.intro_label)

        mode_row = QHBoxLayout()
        configure_layout(mode_row, 'form')
        self.converter_label = QLabel()
        mode_row.addWidget(self.converter_label)
        self.converter_combo = NoWheelComboBox()
        mode_row.addWidget(self.converter_combo, 1)
        layout.addLayout(mode_row)
        self.example_row, self.example_card = build_example_preview_card(
            self, title='', interactive=True)
        self.example_card.clicked.connect(self._on_example_clicked)
        self.converter_combo.currentIndexChanged.connect(self._update_example)
        layout.addWidget(self.example_row)

        input_header = QHBoxLayout()
        configure_layout(input_header, 'form')
        self.input_label = QLabel()
        style_subheading_label(self.input_label)
        input_header.addWidget(self.input_label)
        input_header.addStretch(1)
        self.input_count_label = QLabel()
        self.input_count_label.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        style_help_label(self.input_count_label)
        input_header.addWidget(self.input_count_label)
        layout.addLayout(input_header)
        self.input_text = QPlainTextEdit()
        self.input_text.setMinimumHeight(120)
        self.input_text.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.input_text.textChanged.connect(self._update_input_count)
        layout.addWidget(self.input_text, 1)

        self.output_label = QLabel()
        style_subheading_label(self.output_label)
        layout.addWidget(self.output_label)
        self.output_text = QPlainTextEdit()
        self.output_text.setReadOnly(True)
        self.output_text.setMinimumHeight(120)
        self.output_text.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        layout.addWidget(self.output_text, 1)

        self.result_meta_label = QLabel()
        self.result_meta_label.setWordWrap(True)
        style_help_label(self.result_meta_label)
        self.result_meta_label.hide()
        layout.addWidget(self.result_meta_label)

        self.footer_note_label = QLabel()
        self.footer_note_label.setWordWrap(True)
        self.footer_note_label.setTextFormat(Qt.RichText)
        self.footer_note_label.setOpenExternalLinks(False)
        self.footer_note_label.linkActivated.connect(
            lambda _url: open_url(QUrl(ZHCONVERT_SITE_URL)))
        style_help_label(self.footer_note_label)
        layout.addWidget(self.footer_note_label)

        button_row = QHBoxLayout()
        configure_layout(button_row, 'footer')
        self.clear_button = QPushButton()
        self.copy_button = QPushButton()
        self.close_button = QPushButton()
        self.convert_button = QPushButton()
        self.convert_button.setDefault(True)
        self._set_action_button_icon(self.clear_button, 'edit-clear.png')
        self._set_action_button_icon(self.copy_button, 'edit-copy.png')
        self._set_action_button_icon(self.convert_button, 'convert.png')
        self.clear_button.clicked.connect(self._clear_text)
        self.copy_button.clicked.connect(self._copy_result)
        self.convert_button.clicked.connect(self._start_conversion)
        self.close_button.clicked.connect(self.reject)
        button_row.addWidget(self.clear_button)
        button_row.addWidget(self.copy_button)
        button_row.addStretch(1)
        button_row.addWidget(self.close_button)
        button_row.addWidget(self.convert_button)
        layout.addLayout(button_row)
        apply_dialog_stylesheet(self)

    def _set_action_button_icon(self, button, filename):
        icon = _calibre_icon(filename)
        if icon is not None and not icon.isNull():
            button.setIcon(icon)
            button.setIconSize(QSize(16, 16))

    def _set_result_meta(self, text):
        text = text or ''
        self.result_meta_label.setText(text)
        self.result_meta_label.setVisible(bool(text))

    def apply_translations(self):
        self.setWindowTitle(_('ZhConvert online short-text conversion'))
        self.intro_label.setText(_('ZhConvert short-text intro'))
        self.converter_label.setText(_('Convert to:'))
        selected = self.converter_combo.currentData()
        self.converter_combo.clear()
        for converter_id, label_msgid in ZHCONVERT_CONVERTERS:
            self.converter_combo.addItem(_(label_msgid), converter_id)
        selected_index = self.converter_combo.findData(selected or 'Traditional')
        self.converter_combo.setCurrentIndex(max(0, selected_index))
        self.input_label.setText(_('Text to convert:'))
        self.output_label.setText(_('Converted result:'))
        self.clear_button.setText(_('Clear'))
        self.copy_button.setText(_('Copy result'))
        self.convert_button.setText(_('Convert'))
        self.close_button.setText(_('Close'))
        self.footer_note_label.setText(
            _('ZhConvert footer note').format(url=ZHCONVERT_SITE_URL))
        self._update_example()
        self._update_input_count()

    def _update_example(self, _index=None):
        self.example_card.set_title(_('Example'))
        self.example_card.setToolTip(_('Click example to switch option'))
        converter = self.converter_combo.currentData()
        self.example_card.set_plain_example(
            ZHCONVERT_MODE_EXAMPLES.get(converter) or '')

    def _on_example_clicked(self):
        count = self.converter_combo.count()
        if count <= 1 or self._thread is not None:
            return
        self.converter_combo.setCurrentIndex(
            (self.converter_combo.currentIndex() + 1) % count)
        self.example_card.flash()

    def _update_input_count(self):
        byte_count = len(self.input_text.toPlainText().encode('utf-8'))
        self.input_count_label.setText(
            _('ZhConvert input byte count').format(
                count=byte_count, limit=ZHCONVERT_MAX_INPUT_BYTES))
        self.convert_button.setEnabled(
            self._thread is None
            and byte_count > 0
            and byte_count <= ZHCONVERT_MAX_INPUT_BYTES)

    def _clear_text(self):
        if self._thread is not None:
            return
        self.input_text.clear()
        self.output_text.clear()
        self._set_result_meta('')

    def _copy_result(self):
        result = self.output_text.toPlainText()
        if result:
            QApplication.clipboard().setText(result)

    def _start_conversion(self):
        if self._thread is not None:
            return
        text = self.input_text.toPlainText()
        byte_count = len(text.encode('utf-8'))
        if not text.strip() or byte_count > ZHCONVERT_MAX_INPUT_BYTES:
            self._update_input_count()
            return

        converter = self.converter_combo.currentData()
        self.output_text.clear()
        self._set_result_meta(_('Contacting ZhConvert…'))
        self._set_busy(True)

        thread = QThread(self)
        worker = ZhConvertWorker(text, converter)
        worker.moveToThread(thread)
        thread.started.connect(worker.run)
        worker.succeeded.connect(self._conversion_succeeded)
        worker.failed.connect(self._conversion_failed)
        worker.succeeded.connect(thread.quit)
        worker.failed.connect(thread.quit)
        worker.succeeded.connect(worker.deleteLater)
        worker.failed.connect(worker.deleteLater)
        thread.finished.connect(thread.deleteLater)
        thread.finished.connect(self._request_finished)
        self._thread = thread
        self._worker = worker
        thread.start()

    def _set_busy(self, busy):
        self.converter_combo.setEnabled(not busy)
        self.example_card.setEnabled(not busy)
        self.example_card.set_interactive(not busy)
        self.input_text.setReadOnly(busy)
        self.clear_button.setEnabled(not busy)
        self.close_button.setEnabled(not busy)
        self.convert_button.setEnabled(not busy)

    def _conversion_succeeded(self, result):
        self.output_text.setPlainText(result.get('text') or '')
        mode = self.converter_combo.currentText() or _('Unknown')
        self._set_result_meta(_('ZhConvert result ready').format(mode=mode))

    def _conversion_failed(self, err):
        if not isinstance(err, ZhConvertError):
            err = ZhConvertError('unknown_error', err)
        messages = {
            'empty_text': _('Enter text before sending.'),
            'unsupported_converter': _('The selected conversion mode is not supported.'),
            'text_too_long': _('The text is too long for this short-text tool.'),
            'rate_limited': _('ZhConvert is busy or rate-limiting requests. Please try again later.'),
            'timeout': _('The ZhConvert request timed out.'),
            'network_error': _('Could not connect to ZhConvert. Check your network and try again.'),
            'http_error': _('ZhConvert returned an HTTP error.'),
            'api_error': _('ZhConvert could not convert this text.'),
            'invalid_response': _('ZhConvert returned an invalid response.'),
            'unknown_error': _('An unexpected error occurred during online conversion.'),
        }
        message = messages.get(err.kind, messages['unknown_error'])
        if err.detail and err.kind in ('api_error', 'http_error'):
            message += ' ' + err.detail
        self._set_result_meta(message)

    def _request_finished(self):
        self._thread = None
        self._worker = None
        self._set_busy(False)
        self._update_input_count()

    def reject(self):
        if self._thread is None:
            super().reject()

    def closeEvent(self, event):
        if self._thread is not None:
            event.ignore()
            return
        super().closeEvent(event)


class OpenCCDictionariesDialog(QDialog):
    '''View and copy-on-write edit bundled OpenCC txt dictionaries.'''

    def showEvent(self, event):
        super().showEvent(event)
        schedule_dialog_screen_fit(self)

    def __init__(self, parent, prefs):
        super().__init__(parent)
        self.prefs = prefs
        self._current_name = None
        self._original_text = ''
        self._search_index = None
        self._search_active = False
        self._search_hit_counts = {}
        self._search_filter_file = None
        self.setModal(True)
        self.resize(DICT_MANAGER_DIALOG_SIZE)
        self._build_ui()
        apply_dialog_stylesheet(self)
        self.comment_highlighter.set_palette(self.editor.palette())
        self._populate_list()
        if self.file_list.count() > 1:
            self.file_list.setCurrentRow(1)
        elif self.file_list.count():
            self.file_list.setCurrentRow(0)

    def _build_ui(self):
        layout = QVBoxLayout(self)
        configure_layout(layout, 'dialog')
        header = QHBoxLayout()
        configure_layout(header, 'form')
        self.pin_label = QLabel()
        self.pin_label.setWordWrap(True)
        style_help_label(self.pin_label)
        header.addWidget(self.pin_label, 1)
        self.tip_btn = QPushButton()
        self.tip_btn.clicked.connect(self._show_dictionary_tip)
        icon = _calibre_icon('dialog_information.png')
        if icon is not None and not icon.isNull():
            self.tip_btn.setIcon(icon)
            self.tip_btn.setIconSize(QSize(16, 16))
        header.addWidget(self.tip_btn)
        layout.addLayout(header)

        search_row = QHBoxLayout()
        configure_layout(search_row, 'form')
        self.dict_search = QLineEdit()
        self.dict_search.textChanged.connect(self._on_dict_search_changed)
        self.dict_search.installEventFilter(self)
        search_row.addWidget(self.dict_search, 1)
        self.search_clear_btn = QPushButton()
        self.search_clear_btn.clicked.connect(self._on_search_clear)
        self.search_clear_btn.setEnabled(False)
        search_row.addWidget(self.search_clear_btn)
        self.search_add_btn = QPushButton()
        self.search_add_btn.clicked.connect(self._on_search_add_phrase)
        self.search_add_btn.setEnabled(False)
        search_row.addWidget(self.search_add_btn)
        layout.addLayout(search_row)
        self.dict_search_status = QLabel()
        self.dict_search_status.setWordWrap(False)
        style_help_label(self.dict_search_status)
        status_height = self.dict_search_status.fontMetrics().height() + 6
        self.dict_search_status.setFixedHeight(status_height)
        layout.addWidget(self.dict_search_status)

        body = QHBoxLayout()
        configure_layout(body, 'form')
        self.file_list = QListWidget()
        self.file_list.setMinimumWidth(300)
        self.file_list.setSelectionMode(QAbstractItemView.SingleSelection)
        self.file_list.currentItemChanged.connect(self._on_current_item_changed)
        body.addWidget(self.file_list)
        self.editor = QPlainTextEdit()
        wrap_mode = getattr(QPlainTextEdit, 'WidgetWidth', None)
        if wrap_mode is None:
            wrap_mode = QPlainTextEdit.LineWrapMode.WidgetWidth
        self.editor.setLineWrapMode(wrap_mode)
        self.comment_highlighter = attach_comment_line_highlighter(self.editor)
        self.phrase_panel = self._build_phrase_panel()
        self.search_panel = self._build_search_panel()
        right = QWidget()
        right_layout = QVBoxLayout(right)
        configure_layout(right_layout, 'zero')
        right_layout.addWidget(self.editor, 1)
        right_layout.addWidget(self.phrase_panel, 1)
        right_layout.addWidget(self.search_panel, 1)
        body.addWidget(right, 1)
        layout.addLayout(body, 1)

        buttons = QHBoxLayout()
        configure_layout(buttons, 'form')
        self.save_btn = QPushButton()
        self.save_btn.clicked.connect(self._save_current)
        buttons.addWidget(self.save_btn)
        self.restore_btn = QPushButton()
        self.restore_btn.clicked.connect(self._restore_current)
        buttons.addWidget(self.restore_btn)
        self.folder_btn = QPushButton()
        self.folder_btn.clicked.connect(self._open_folder)
        buttons.addWidget(self.folder_btn)
        buttons.addStretch(1)
        self.close_box = QDialogButtonBox(QDialogButtonBox.Close)
        self.close_box.rejected.connect(self.reject)
        buttons.addWidget(self.close_box)
        layout.addLayout(buttons)
        self.apply_translations()

    def _build_phrase_panel(self):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            PHRASE_DIRECTIONS)
        panel = QWidget()
        layout = QVBoxLayout(panel)
        configure_layout(layout, 'form')
        self.phrase_table = QTableWidget(0, 3)
        self.phrase_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.phrase_table.setSelectionMode(QAbstractItemView.SingleSelection)
        no_edit = getattr(QAbstractItemView, 'NoEditTriggers', None)
        if no_edit is None:
            no_edit = QAbstractItemView.EditTrigger.NoEditTriggers
        self.phrase_table.setEditTriggers(no_edit)
        self.phrase_table.verticalHeader().setVisible(False)
        self.phrase_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        _configure_wrap_table(self.phrase_table)
        header = self.phrase_table.horizontalHeader()
        contents_mode = _qt_header_resize_to_contents()
        stretch_mode = _qt_header_stretch()
        if contents_mode is not None:
            header.setSectionResizeMode(0, contents_mode)
            header.setSectionResizeMode(1, stretch_mode or contents_mode)
            header.setSectionResizeMode(2, stretch_mode or contents_mode)
        self.phrase_table.itemSelectionChanged.connect(self._on_phrase_row_changed)
        layout.addWidget(self.phrase_table, 1)

        form = QHBoxLayout()
        configure_layout(form, 'form')
        self.phrase_direction_label = QLabel()
        configure_form_label(self.phrase_direction_label)
        form.addWidget(self.phrase_direction_label)
        self.phrase_direction = NoWheelComboBox()
        for direction in PHRASE_DIRECTIONS:
            self.phrase_direction.addItem('', direction)
        form.addWidget(self.phrase_direction, 1)
        layout.addLayout(form)

        pair = QHBoxLayout()
        configure_layout(pair, 'form')
        self.phrase_source_label = QLabel()
        configure_form_label(self.phrase_source_label)
        pair.addWidget(self.phrase_source_label)
        self.phrase_source = QLineEdit()
        self._source_model = QStringListModel(self)
        self._source_completer = QCompleter(self._source_model, self)
        self._source_completer.setCaseSensitivity(_qt_case_insensitive())
        match_contains = _qt_match_contains()
        if match_contains is not None and hasattr(self._source_completer, 'setFilterMode'):
            self._source_completer.setFilterMode(match_contains)
        self._source_completer.activated.connect(self._on_source_completer_activated)
        self.phrase_source.setCompleter(self._source_completer)
        pair.addWidget(self.phrase_source, 1)
        self.phrase_swap_btn = QPushButton()
        self.phrase_swap_btn.clicked.connect(self._on_phrase_swap)
        pair.addWidget(self.phrase_swap_btn)
        self.phrase_target_label = QLabel()
        configure_form_label(self.phrase_target_label)
        pair.addWidget(self.phrase_target_label)
        self.phrase_target = QLineEdit()
        pair.addWidget(self.phrase_target, 1)
        layout.addLayout(pair)

        actions = QHBoxLayout()
        configure_layout(actions, 'form')
        self.phrase_add_btn = QPushButton()
        self.phrase_add_btn.clicked.connect(self._on_phrase_add)
        actions.addWidget(self.phrase_add_btn)
        self.phrase_update_btn = QPushButton()
        self.phrase_update_btn.clicked.connect(self._on_phrase_update)
        actions.addWidget(self.phrase_update_btn)
        self.phrase_delete_btn = QPushButton()
        self.phrase_delete_btn.clicked.connect(self._on_phrase_delete)
        actions.addWidget(self.phrase_delete_btn)
        actions.addStretch(1)
        layout.addLayout(actions)
        self.phrase_hint_label = QLabel()
        self.phrase_hint_label.setWordWrap(True)
        style_help_label(self.phrase_hint_label)
        layout.addWidget(self.phrase_hint_label)
        panel.hide()
        return panel

    def _build_search_panel(self):
        panel = QWidget()
        layout = QVBoxLayout(panel)
        configure_layout(layout, 'zero')
        self.search_blank_label = QLabel()
        self.search_blank_label.setWordWrap(True)
        self.search_blank_label.setAlignment(
            getattr(Qt, 'AlignCenter', None) or Qt.AlignmentFlag.AlignCenter)
        style_help_label(self.search_blank_label)
        layout.addWidget(self.search_blank_label, 1)
        self.search_table = QTableWidget(0, 3)
        self.search_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.search_table.setSelectionMode(QAbstractItemView.SingleSelection)
        no_edit = getattr(QAbstractItemView, 'NoEditTriggers', None)
        if no_edit is None:
            no_edit = QAbstractItemView.EditTrigger.NoEditTriggers
        self.search_table.setEditTriggers(no_edit)
        self.search_table.verticalHeader().setVisible(False)
        _configure_wrap_table(self.search_table)
        header = self.search_table.horizontalHeader()
        contents_mode = _qt_header_resize_to_contents()
        stretch_mode = _qt_header_stretch()
        if contents_mode is not None:
            header.setSectionResizeMode(0, contents_mode)
            header.setSectionResizeMode(1, stretch_mode or contents_mode)
            header.setSectionResizeMode(2, stretch_mode or contents_mode)
        self.search_table.cellDoubleClicked.connect(self._on_search_result_activated)
        layout.addWidget(self.search_table, 1)
        panel.hide()
        return panel

    def apply_translations(self):
        self.setWindowTitle(_('OpenCC dictionaries'))
        from calibre_plugins.chinese_text_conversion.library_flow import (
            friendly_opencc_lexicon_label)
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            PHRASE_DIRECTIONS, phrase_direction_label)
        self.pin_label.setText(
            _('Built-in dictionaries: {}').format(friendly_opencc_lexicon_label()))
        self.tip_btn.setText(_('Dictionary tip'))
        self.tip_btn.setToolTip(_('Dictionary tip hint'))
        if getattr(self, 'comment_highlighter', None) is not None:
            self.comment_highlighter.set_palette(self.editor.palette())
        self.save_btn.setText(_('Save local dictionary'))
        self.restore_btn.setText(_('Delete custom data'))
        self.folder_btn.setText(_('Open dictionary folder'))
        self.dict_search.setPlaceholderText(_('Search all dictionaries'))
        self.dict_search.setToolTip('')
        self.search_blank_label.setText(_('Dictionary search blank hint'))
        self._refresh_search_status()
        self.search_table.setHorizontalHeaderLabels([
            _('Dictionary'),
            _('Original phrase'),
            _('Target phrase'),
        ])
        if self._search_active:
            self._ensure_search_result_item()
            self._reload_search_results()
        self.phrase_table.setHorizontalHeaderLabels([
            _('Conversion direction'),
            _('Original phrase'),
            _('Target phrase'),
        ])
        self.phrase_direction_label.setText(_('Conversion direction'))
        current_dir = self.phrase_direction.currentData()
        self.phrase_direction.blockSignals(True)
        for index, direction in enumerate(PHRASE_DIRECTIONS):
            self.phrase_direction.setItemText(index, phrase_direction_label(direction))
            self.phrase_direction.setItemData(index, direction)
        if current_dir:
            found = self.phrase_direction.findData(current_dir)
            if found >= 0:
                self.phrase_direction.setCurrentIndex(found)
        self.phrase_direction.blockSignals(False)
        self.phrase_source_label.setText(_('Original phrase'))
        self.phrase_target_label.setText(_('Target phrase'))
        self.phrase_source.setPlaceholderText(_('Original phrase'))
        self.phrase_target.setPlaceholderText(_('Target phrase'))
        self.phrase_swap_btn.setText(_('Swap phrase sides'))
        self.phrase_swap_btn.setToolTip(_('Swap phrase sides hint'))
        self.phrase_add_btn.setText(_('Add phrase'))
        self.search_clear_btn.setText(_('Clear search input'))
        self.search_add_btn.setText(_('Add phrase'))
        self.phrase_update_btn.setText(_('Update phrase'))
        self.phrase_delete_btn.setText(_('Delete phrase'))
        self._refresh_phrase_chrome()
        self._refresh_list_labels()
        if self._current_name:
            self._reload_phrase_table()

    def _item_label(self, name):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            USER_PHRASES_FILE, dictionary_display_name, is_overridden)
        if name == SEARCH_RESULTS_NAME:
            label = _('Search results')
        else:
            label = dictionary_display_name(name)
            if name != USER_PHRASES_FILE and is_overridden(name):
                label = _('{} (custom)').format(label)
        count = self._search_hit_counts.get(name)
        if count:
            return '{}({})'.format(label, count)
        return label

    def _populate_list(self):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            MANAGED_DICT_FILES)
        self.file_list.blockSignals(True)
        self.file_list.clear()
        search_item = QListWidgetItem(self._item_label(SEARCH_RESULTS_NAME))
        search_item.setData(Qt.UserRole, SEARCH_RESULTS_NAME)
        self.file_list.addItem(search_item)
        for name in MANAGED_DICT_FILES:
            item = QListWidgetItem(self._item_label(name))
            item.setData(Qt.UserRole, name)
            self.file_list.addItem(item)
        self.file_list.blockSignals(False)

    def _search_hit_brush(self):
        window = self.palette().window()
        if hasattr(window, 'color'):
            window = window.color()
        if window.lightness() < 128:
            return QBrush(QColor(92, 74, 28))
        return QBrush(QColor(246, 227, 176))

    def _refresh_list_labels(self):
        hit_brush = self._search_hit_brush()
        clear_brush = QBrush()
        for row in range(self.file_list.count()):
            item = self.file_list.item(row)
            name = item.data(Qt.UserRole)
            item.setText(self._item_label(name))
            if self._search_hit_counts.get(name):
                item.setBackground(hit_brush)
            else:
                item.setBackground(clear_brush)

    def _is_dirty(self):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            USER_PHRASES_FILE)
        if self._current_name == USER_PHRASES_FILE:
            return False
        return self.editor.toPlainText() != self._original_text

    def _on_current_item_changed(self, current, _previous):
        if current is None:
            return
        name = current.data(Qt.UserRole)
        query = (self.dict_search.text() or '').strip()
        if name == SEARCH_RESULTS_NAME:
            self._search_active = True
            self._search_filter_file = None
            self._show_search_panel()
            self._reload_search_results()
            return
        if query:
            self._search_active = True
            self._search_filter_file = name
            self._show_search_panel()
            self._reload_search_results()
            return
        if name == self._current_name:
            self._restore_dict_view()
            return
        if self._current_name and self._is_dirty():
            from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
                dictionary_display_name)
            if ask_confirm(
                    self, _('Save local dictionary'),
                    _('Save changes to {}?').format(
                        dictionary_display_name(self._current_name)),
                    default_yes=True):
                if not self._save_named(self._current_name, self.editor.toPlainText()):
                    self._select_name(self._current_name)
                    return
        self._load_named(name)

    def _select_name(self, name):
        for row in range(self.file_list.count()):
            item = self.file_list.item(row)
            if item.data(Qt.UserRole) == name:
                self.file_list.blockSignals(True)
                self.file_list.setCurrentRow(row)
                self.file_list.blockSignals(False)
                return

    def _load_named(self, name):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            USER_PHRASES_FILE, ensure_user_phrases_file,
            import_legacy_user_phrases_if_needed,
            read_effective_dict_text)
        if name == USER_PHRASES_FILE:
            ensure_user_phrases_file()
        self._current_name = name
        if name == USER_PHRASES_FILE:
            import_legacy_user_phrases_if_needed()
            self._show_phrase_panel()
            self._reload_phrase_table()
            self._refresh_list_labels()
            return
        self._show_text_editor()
        self._original_text = annotate_dict_display_text(
            read_effective_dict_text(name))
        self.editor.setPlainText(self._original_text)

    def _show_phrase_panel(self):
        self.editor.hide()
        self.search_panel.hide()
        self.phrase_panel.show()
        self._refresh_phrase_chrome()

    def _show_text_editor(self):
        self.phrase_panel.hide()
        self.search_panel.hide()
        self.editor.show()
        self._refresh_phrase_chrome()

    def _show_search_panel(self):
        self.editor.hide()
        self.phrase_panel.hide()
        self.search_panel.show()
        self._refresh_phrase_chrome()

    def _restore_dict_view(self):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            USER_PHRASES_FILE)
        if self._current_name == USER_PHRASES_FILE:
            self._show_phrase_panel()
            self._reload_phrase_table()
            return
        self._show_text_editor()

    def _refresh_phrase_chrome(self):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            USER_PHRASES_FILE)
        phrase_mode = self._current_name == USER_PHRASES_FILE
        search_mode = not self.search_panel.isHidden()
        self.save_btn.setEnabled(not phrase_mode and not search_mode)
        self.restore_btn.setEnabled(not search_mode)
        self.restore_btn.setText(_('Delete custom data'))

    def _dictionary_tip_text(self):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            USER_PHRASES_FILE)
        if self._current_name == USER_PHRASES_FILE:
            return _('Custom phrases intro')
        if self._current_name == 'ExtensionPhrases.txt':
            return _('Plugin phrase list intro')
        if self._current_name == 'T2SExtensionPhrases.txt':
            return _('Plugin simplified phrase list intro')
        if self._current_name == 'KeepCharacters.txt':
            return _('Kept characters intro')
        if self._current_name == 'KeepCharacterExceptions.txt':
            return _('Kept-character exceptions intro')
        return _('OpenCC dictionaries intro')

    def _show_dictionary_tip(self):
        show_notice(self, _('Dictionary tip'), self._dictionary_tip_text(), show=True)

    def _current_phrase_direction(self):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            DEFAULT_PHRASE_DIRECTION)
        data = self.phrase_direction.currentData()
        return data or DEFAULT_PHRASE_DIRECTION

    def _set_phrase_hint(self, text):
        self.phrase_hint_label.setText(text or '')

    def _phrase_form_values(self):
        return (
            self._current_phrase_direction(),
            self.phrase_source.text().strip(),
            self.phrase_target.text().strip(),
        )

    def _reload_phrase_table(self):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            load_user_phrases, phrase_direction_label, user_phrase_sources)
        self.phrase_table.blockSignals(True)
        self.phrase_table.setRowCount(0)
        for phrase in load_user_phrases():
            row = self.phrase_table.rowCount()
            self.phrase_table.insertRow(row)
            direction_item = QTableWidgetItem(
                phrase_direction_label(phrase['direction']))
            direction_item.setData(Qt.UserRole, phrase)
            self.phrase_table.setItem(row, 0, direction_item)
            self.phrase_table.setItem(
                row, 1, QTableWidgetItem(unicode_char_label(phrase['source'])))
            self.phrase_table.setItem(
                row, 2, QTableWidgetItem(unicode_char_label(phrase['target'])))
        self.phrase_table.blockSignals(False)
        self.phrase_table.resizeRowsToContents()
        self._source_model.setStringList(user_phrase_sources())

    def _invalidate_search_index(self):
        self._search_index = None

    def _search_result_row(self):
        for row in range(self.file_list.count()):
            item = self.file_list.item(row)
            if item is not None and item.data(Qt.UserRole) == SEARCH_RESULTS_NAME:
                return row
        return -1

    def _ensure_search_result_item(self):
        row = self._search_result_row()
        if row >= 0:
            item = self.file_list.item(row)
            item.setText(self._item_label(SEARCH_RESULTS_NAME))
            return item
        item = QListWidgetItem(self._item_label(SEARCH_RESULTS_NAME))
        item.setData(Qt.UserRole, SEARCH_RESULTS_NAME)
        self.file_list.insertItem(0, item)
        return item

    def _select_search_results(self):
        self._ensure_search_result_item()
        self._select_name(SEARCH_RESULTS_NAME)

    def _enter_search_mode(self):
        self._search_active = True
        self._search_filter_file = None
        self._select_search_results()
        self._show_search_panel()
        self._reload_search_results()

    def _leave_search_focus(self):
        self.dict_search.clearFocus()
        if (self.dict_search.text() or '').strip():
            return
        self._search_active = False
        self._search_filter_file = None
        self._search_hit_counts = {}
        self._refresh_list_labels()
        self._refresh_search_status()
        if self._current_name:
            self._select_name(self._current_name)
        self._restore_dict_view()

    def _on_dict_search_changed(self, text):
        query = (text or '').strip()
        if self._current_name and self._is_dirty():
            self._invalidate_search_index()
        self._enter_search_mode()

    def eventFilter(self, obj, event):
        if obj is getattr(self, 'dict_search', None):
            event_type = event.type()
            focus_in = getattr(QEvent, 'FocusIn', None)
            if focus_in is None:
                focus_in = QEvent.Type.FocusIn
            key_press = getattr(QEvent, 'KeyPress', None)
            if key_press is None:
                key_press = QEvent.Type.KeyPress
            if event_type == focus_in:
                self._enter_search_mode()
            elif event_type == key_press:
                escape = getattr(Qt, 'Key_Escape', None)
                if escape is None:
                    escape = Qt.Key.Key_Escape
                if event.key() == escape:
                    self._leave_search_focus()
                    return True
        return QDialog.eventFilter(self, obj, event)

    def _dictionary_search_text(self, name):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            USER_PHRASES_FILE, read_effective_dict_text)
        if name == self._current_name and name != USER_PHRASES_FILE:
            return strip_dict_display_codes(self.editor.toPlainText())
        return read_effective_dict_text(name)

    def _build_search_index(self):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            MANAGED_DICT_FILES, USER_PHRASES_FILE, dictionary_display_name,
            load_user_phrases, phrase_direction_label)
        entries = []
        for name in MANAGED_DICT_FILES:
            label = dictionary_display_name(name)
            if name == USER_PHRASES_FILE:
                for phrase in load_user_phrases():
                    entries.append({
                        'file': name,
                        'dictionary': '{} · {}'.format(
                            label, phrase_direction_label(phrase['direction'])),
                        'source': phrase['source'],
                        'target': phrase['target'],
                        'line': None,
                        'direction': phrase['direction'],
                    })
                continue
            text = self._dictionary_search_text(name)
            for line_no, line in enumerate(text.splitlines()):
                stripped = line.strip()
                if not stripped or stripped.startswith('#') or '\t' not in stripped:
                    continue
                source, raw_target = stripped.split('\t', 1)
                source = source.strip()
                target = raw_target.split(' ')[0].strip()
                if not source:
                    continue
                entries.append({
                    'file': name,
                    'dictionary': label,
                    'source': source,
                    'target': target,
                    'line': line_no,
                    'direction': None,
                })
        self._search_index = entries
        return entries

    def _reload_search_results(self):
        raw = self.dict_search.text() or ''
        query = raw.strip().lower()
        self.search_clear_btn.setEnabled(bool(raw))
        if not query:
            self.search_table.setRowCount(0)
            self.search_table.hide()
            self.search_blank_label.show()
            self.search_add_btn.setEnabled(False)
            self._search_hit_counts = {}
            self._search_filter_file = None
            self._refresh_list_labels()
            self._refresh_search_status()
            return
        self.search_blank_label.hide()
        self.search_table.show()
        entries = self._search_index
        if entries is None:
            entries = self._build_search_index()
        counts = {SEARCH_RESULTS_NAME: 0}
        matched = []
        for entry in entries:
            haystack = ' '.join((
                entry['dictionary'],
                entry['source'],
                entry['target'],
            )).lower()
            if query not in haystack:
                continue
            matched.append(entry)
            counts[SEARCH_RESULTS_NAME] = counts.get(SEARCH_RESULTS_NAME, 0) + 1
            counts[entry['file']] = counts.get(entry['file'], 0) + 1
        self._search_hit_counts = counts
        self._refresh_list_labels()
        self.search_table.blockSignals(True)
        self.search_table.setRowCount(0)
        hits = 0
        for entry in matched:
            if (self._search_filter_file
                    and entry['file'] != self._search_filter_file):
                continue
            row = self.search_table.rowCount()
            self.search_table.insertRow(row)
            dict_item = QTableWidgetItem(entry['dictionary'])
            dict_item.setData(Qt.UserRole, entry)
            self.search_table.setItem(row, 0, dict_item)
            self.search_table.setItem(
                row, 1, QTableWidgetItem(unicode_char_label(entry['source'])))
            self.search_table.setItem(
                row, 2, QTableWidgetItem(unicode_char_label(entry['target'])))
            hits += 1
        self.search_table.blockSignals(False)
        self.search_table.resizeRowsToContents()
        self.search_add_btn.setEnabled(hits == 0)
        self._refresh_search_status(hits)

    def _refresh_search_status(self, hits=None):
        query = (self.dict_search.text() or '').strip()
        if not query:
            self.dict_search_status.setText('')
            return
        if hits is None:
            hits = self.search_table.rowCount()
        if hits:
            self.dict_search_status.setText(
                _('Dictionary search hits: {}').format(hits))
        else:
            self.dict_search_status.setText(_('Dictionary search no hits'))

    def _selected_search_entry(self):
        items = self.search_table.selectedItems()
        if not items:
            return None
        item = self.search_table.item(items[0].row(), 0)
        if item is None:
            return None
        return item.data(Qt.UserRole)

    def _on_search_result_activated(self, _row, _column):
        entry = self._selected_search_entry()
        if not entry:
            return
        self._open_search_entry(entry)

    def _on_search_clear(self):
        if not (self.dict_search.text() or ''):
            return
        self.dict_search.clear()
        self.dict_search.setFocus()

    def _on_search_add_phrase(self):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            USER_PHRASES_FILE)
        query = (self.dict_search.text() or '').strip()
        if not query:
            return
        self.dict_search.blockSignals(True)
        self.dict_search.clear()
        self.dict_search.blockSignals(False)
        self.dict_search.clearFocus()
        self._search_active = False
        self._search_filter_file = None
        self._search_hit_counts = {}
        self._refresh_list_labels()
        self._refresh_search_status()
        self.search_clear_btn.setEnabled(False)
        self.search_add_btn.setEnabled(False)
        self._select_name(USER_PHRASES_FILE)
        self._load_named(USER_PHRASES_FILE)
        self.phrase_table.clearSelection()
        self.phrase_source.setText(query)
        self.phrase_target.clear()
        self.phrase_target.setFocus()
        self._set_phrase_hint(_('Search add phrase hint'))

    def _open_search_entry(self, entry):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            USER_PHRASES_FILE)
        name = entry.get('file')
        if not name:
            return
        if self._current_name and self._current_name != name and self._is_dirty():
            from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
                dictionary_display_name)
            if ask_confirm(
                    self, _('Save local dictionary'),
                    _('Save changes to {}?').format(
                        dictionary_display_name(self._current_name)),
                    default_yes=True):
                if not self._save_named(
                        self._current_name, self.editor.toPlainText()):
                    return
        self._select_name(name)
        if name != self._current_name:
            self._load_named(name)
        else:
            self._restore_dict_view()
        if name == USER_PHRASES_FILE:
            self._select_phrase_row(entry.get('direction'), entry.get('source'))
            return
        line_no = entry.get('line')
        if line_no is None:
            return
        block = self.editor.document().findBlockByLineNumber(int(line_no))
        if not block.isValid():
            return
        cursor = self.editor.textCursor()
        start = block.position()
        end = start + max(0, block.length() - 1)
        cursor.setPosition(start)
        keep_anchor = getattr(
            getattr(QTextCursor, 'MoveMode', QTextCursor), 'KeepAnchor', None)
        if keep_anchor is None:
            keep_anchor = QTextCursor.KeepAnchor
        cursor.setPosition(end, keep_anchor)
        self.editor.setTextCursor(cursor)
        self.editor.centerCursor()

    def _selected_phrase(self):
        items = self.phrase_table.selectedItems()
        if not items:
            return None
        item = self.phrase_table.item(items[0].row(), 0)
        if item is None:
            return None
        return item.data(Qt.UserRole)

    def _select_phrase_row(self, direction, source):
        for row in range(self.phrase_table.rowCount()):
            item = self.phrase_table.item(row, 0)
            phrase = item.data(Qt.UserRole) if item is not None else None
            if phrase and phrase['direction'] == direction and phrase['source'] == source:
                self.phrase_table.blockSignals(True)
                self.phrase_table.selectRow(row)
                self.phrase_table.scrollToItem(item)
                self.phrase_table.blockSignals(False)
                self._fill_phrase_form(phrase)
                return True
        return False

    def _fill_phrase_form(self, phrase):
        if not phrase:
            return
        found = self.phrase_direction.findData(phrase['direction'])
        if found >= 0:
            self.phrase_direction.setCurrentIndex(found)
        self.phrase_source.setText(phrase['source'])
        self.phrase_target.setText(phrase['target'])

    def _on_phrase_row_changed(self):
        phrase = self._selected_phrase()
        if phrase:
            self._fill_phrase_form(phrase)
            self._set_phrase_hint('')

    def _on_source_completer_activated(self, text):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            find_user_phrase)
        existing = find_user_phrase(self._current_phrase_direction(), text)
        if not existing:
            return
        self.phrase_source.deselect()
        popup = self._source_completer.popup()
        if popup is not None:
            popup.hide()
            clear_sel = getattr(popup, 'clearSelection', None)
            if callable(clear_sel):
                clear_sel()
        self._select_phrase_row(existing['direction'], existing['source'])
        self._set_phrase_hint(_('This phrase is already added.'))

    def _on_phrase_swap(self):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            PHRASE_DIRECTION_S2T, PHRASE_DIRECTION_S2TW, PHRASE_DIRECTION_S2HK,
            PHRASE_DIRECTION_T2S, PHRASE_DIRECTION_TW2S, PHRASE_DIRECTION_HK2S)
        source = self.phrase_source.text()
        target = self.phrase_target.text()
        self.phrase_source.setText(target)
        self.phrase_target.setText(source)
        reverse = {
            PHRASE_DIRECTION_S2T: PHRASE_DIRECTION_T2S,
            PHRASE_DIRECTION_T2S: PHRASE_DIRECTION_S2T,
            PHRASE_DIRECTION_S2TW: PHRASE_DIRECTION_TW2S,
            PHRASE_DIRECTION_TW2S: PHRASE_DIRECTION_S2TW,
            PHRASE_DIRECTION_S2HK: PHRASE_DIRECTION_HK2S,
            PHRASE_DIRECTION_HK2S: PHRASE_DIRECTION_S2HK,
        }.get(self._current_phrase_direction())
        if reverse:
            found = self.phrase_direction.findData(reverse)
            if found >= 0:
                self.phrase_direction.setCurrentIndex(found)
        self._set_phrase_hint('')

    def _on_phrase_add(self):
        from calibre_plugins.chinese_text_conversion.resources.jieba_loader import (
            reinject_opencc_phrases)
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            add_user_phrase, find_user_phrase)
        direction, source, target = self._phrase_form_values()
        if not source or not target:
            self._set_phrase_hint(_('Enter both phrases.'))
            return
        existing = find_user_phrase(direction, source)
        if existing:
            self._select_phrase_row(direction, source)
            self._set_phrase_hint(_('This phrase is already added.'))
            return
        phrase, status = add_user_phrase(direction, source, target)
        if status != 'ok':
            self._set_phrase_hint(_('Enter both phrases.'))
            return
        try:
            reinject_opencc_phrases()
        except Exception:
            pass
        self._reload_phrase_table()
        self._select_phrase_row(phrase['direction'], phrase['source'])
        self._refresh_list_labels()
        self._invalidate_search_index()
        self._set_phrase_hint('')

    def _on_phrase_update(self):
        from calibre_plugins.chinese_text_conversion.resources.jieba_loader import (
            reinject_opencc_phrases)
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            update_user_phrase)
        selected = self._selected_phrase()
        if not selected:
            self._set_phrase_hint(_('Select a phrase to update.'))
            return
        direction, source, target = self._phrase_form_values()
        if not source or not target:
            self._set_phrase_hint(_('Enter both phrases.'))
            return
        phrase, status = update_user_phrase(
            selected['direction'], selected['source'], direction, source, target)
        if status == 'duplicate':
            self._select_phrase_row(direction, source)
            self._set_phrase_hint(_('This phrase is already added.'))
            return
        if status != 'ok':
            self._set_phrase_hint(_('Enter both phrases.'))
            return
        try:
            reinject_opencc_phrases()
        except Exception:
            pass
        self._reload_phrase_table()
        self._select_phrase_row(phrase['direction'], phrase['source'])
        self._refresh_list_labels()
        self._invalidate_search_index()
        self._set_phrase_hint('')

    def _on_phrase_delete(self):
        from calibre_plugins.chinese_text_conversion.resources.jieba_loader import (
            reinject_opencc_phrases)
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            delete_user_phrase)
        selected = self._selected_phrase()
        if not selected:
            self._set_phrase_hint(_('Select a phrase to delete.'))
            return
        if not delete_user_phrase(selected['direction'], selected['source']):
            self._set_phrase_hint(_('Select a phrase to delete.'))
            return
        try:
            reinject_opencc_phrases()
        except Exception:
            pass
        self.phrase_source.clear()
        self.phrase_target.clear()
        self._reload_phrase_table()
        self._refresh_list_labels()
        self._invalidate_search_index()
        self._set_phrase_hint('')

    def _save_named(self, name, text):
        from calibre_plugins.chinese_text_conversion.resources.jieba_loader import (
            reinject_opencc_phrases)
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            save_override)
        clean = strip_dict_display_codes(text)
        try:
            save_override(name, clean)
        except Exception:
            show_problem(
                self, _('Save local dictionary'),
                _('Could not save the local dictionary.'),
                show=True)
            return False
        display = annotate_dict_display_text(clean)
        if self.editor.toPlainText() != display:
            self.editor.setPlainText(display)
        self._original_text = display
        try:
            reinject_opencc_phrases()
        except Exception:
            pass
        self._refresh_list_labels()
        self._invalidate_search_index()
        return True

    def _save_current(self):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            USER_PHRASES_FILE)
        if not self._current_name or self._current_name == USER_PHRASES_FILE:
            return
        if self._save_named(self._current_name, self.editor.toPlainText()):
            from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
                dictionary_display_name)
            show_notice(
                self, _('Save local dictionary'),
                _('Saved local dictionary: {}').format(
                    dictionary_display_name(self._current_name)),
                show=True)

    def _restore_current(self):
        from calibre_plugins.chinese_text_conversion.resources.jieba_loader import (
            reinject_opencc_phrases)
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            USER_PHRASES_FILE, clear_user_phrases, dictionary_display_name,
            ensure_user_phrases_file, has_user_phrases, is_overridden,
            restore_bundled)
        name = self._current_name
        if not name:
            return
        if name == USER_PHRASES_FILE:
            if not has_user_phrases():
                show_notice(
                    self, _('Delete custom data'),
                    _('No custom phrases to clear.'),
                    show=True)
                return
            if not ask_confirm(
                    self, _('Delete custom data'),
                    _('Clear custom phrases?'),
                    default_yes=False):
                return
            clear_user_phrases()
            ensure_user_phrases_file()
            try:
                reinject_opencc_phrases()
            except Exception:
                pass
            self._reload_phrase_table()
            self.phrase_source.clear()
            self.phrase_target.clear()
            self._refresh_list_labels()
            self._invalidate_search_index()
            show_notice(
                self, _('Delete custom data'),
                _('Cleared custom phrases.'),
                show=True)
            return
        if not is_overridden(name) and not self._is_dirty():
            show_notice(
                self, _('Delete custom data'),
                _('This dictionary is already using the bundled file.'),
                show=True)
            return
        if not ask_confirm(
                self, _('Delete custom data'),
                _('Restore the bundled OpenCC file for {}? '
                  'Local edits will be discarded.').format(
                      dictionary_display_name(name)),
                default_yes=False):
            return
        restore_bundled(name)
        try:
            reinject_opencc_phrases()
        except Exception:
            pass
        self._load_named(name)
        self._refresh_list_labels()
        self._invalidate_search_index()
        show_notice(
            self, _('Delete custom data'),
            _('Restored bundled dictionary: {}').format(
                dictionary_display_name(name)),
            show=True)

    def _open_folder(self):
        from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
            USER_PHRASES_FILE, ensure_user_dict_dir, ensure_user_phrases_file)
        if (self._current_name and self._current_name != USER_PHRASES_FILE
                and self._is_dirty()):
            self._save_named(self._current_name, self.editor.toPlainText())
        ensure_user_phrases_file()
        path = ensure_user_dict_dir()
        self._refresh_list_labels()
        open_url(QUrl.fromLocalFile(path))

    def reject(self):
        if self._current_name and self._is_dirty():
            from calibre_plugins.chinese_text_conversion.resources.user_dicts import (
                dictionary_display_name)
            if ask_confirm(
                    self, _('Save local dictionary'),
                    _('Save changes to {}?').format(
                        dictionary_display_name(self._current_name)),
                    default_yes=True):
                if not self._save_named(
                        self._current_name, self.editor.toPlainText()):
                    return
        super().reject()


class PluginAboutDialog(QDialog):
    '''User-facing introduction: quick start, plugin summary, related plugins.'''

    def showEvent(self, event):
        super().showEvent(event)
        schedule_dialog_screen_fit(self)
        self._mark_about_checked()

    def __init__(self, parent, prefs, first_run=False):
        super().__init__(parent)
        self.prefs = prefs
        self.first_run = first_run
        # Keep About strictly modal to its parent config dialog.
        self.setModal(True)
        self.setWindowModality(Qt.WindowModal)
        self._build_ui()
        apply_ui_language_from_prefs(self.prefs)
        self.apply_translations()

    def _build_ui(self):
        self.setMinimumSize(QSize(620, 560))
        layout = QVBoxLayout(self)
        configure_layout(layout, 'dialog')

        scroll = QScrollArea(self)
        polish_scroll_area(scroll)
        scroll.setWidgetResizable(True)
        content = QWidget()
        content_layout = QVBoxLayout(content)
        configure_layout(content_layout, 'sections')

        identity, self.title_label, self.version_label = build_about_identity()
        content_layout.addWidget(identity)

        self.first_run_lang_row = QWidget()
        first_run_lang_layout = QHBoxLayout(self.first_run_lang_row)
        first_run_lang_layout.setContentsMargins(0, 0, 0, 0)
        configure_layout(first_run_lang_layout, 'form')
        self.first_run_ui_lang_label = QLabel()
        configure_form_label(self.first_run_ui_lang_label)
        first_run_lang_layout.addWidget(self.first_run_ui_lang_label)
        self.first_run_ui_lang_combo = NoWheelComboBox()
        self.first_run_ui_lang_combo.addItems(ui_language_combo_items())
        self.first_run_ui_lang_combo.blockSignals(True)
        self.first_run_ui_lang_combo.setCurrentIndex(
            normalize_ui_language(self.prefs.get(
                'ui_language', detect_calibre_ui_language())))
        self.first_run_ui_lang_combo.blockSignals(False)
        self.first_run_ui_lang_combo.currentIndexChanged.connect(
            self._on_first_run_ui_language_changed)
        first_run_lang_layout.addWidget(self.first_run_ui_lang_combo, 1)
        content_layout.addWidget(self.first_run_lang_row)

        self.first_run_intro_label = QLabel()
        self.first_run_intro_label.setWordWrap(True)
        content_layout.addWidget(self.first_run_intro_label)

        self.description_label = QLabel()
        self.description_label.setWordWrap(True)
        content_layout.addWidget(self.description_label)

        self.latest_update_gap = QWidget()
        self.latest_update_gap.setFixedHeight(28)
        content_layout.addWidget(self.latest_update_gap)

        self.latest_update_label = QLabel()
        self.latest_update_label.setWordWrap(True)
        content_layout.addWidget(self.latest_update_label)

        self.mobile_read_link_label = QLabel()
        self.mobile_read_link_label.setWordWrap(True)
        self.mobile_read_link_label.setTextFormat(Qt.RichText)
        self.mobile_read_link_label.setOpenExternalLinks(False)
        self.mobile_read_link_label.linkActivated.connect(
            lambda url: open_url(QUrl(url)))
        content_layout.addWidget(self.mobile_read_link_label)

        self.section_divider_label = QLabel()
        self.section_divider_label.setAlignment(Qt.AlignLeft)
        content_layout.addWidget(self.section_divider_label)

        # Card and section titles stay at the dialog's body size. The About
        # name above is larger; copying that font made these titles oversized.
        feat_font = self.font()
        feat_font.setBold(True)

        self.recommend_heading_label = QLabel()
        self.recommend_heading_label.setFont(feat_font)
        content_layout.addWidget(self.recommend_heading_label)

        self.recommend_markdown_card = QWidget()
        style_recommend_card(self.recommend_markdown_card)
        markdown_layout = QHBoxLayout(self.recommend_markdown_card)
        markdown_layout.setContentsMargins(12, 10, 12, 10)
        markdown_layout.setSpacing(12)
        markdown_text_layout = QVBoxLayout()
        markdown_text_layout.setContentsMargins(0, 0, 0, 0)
        markdown_text_layout.setSpacing(2)
        self.recommend_markdown_title = QLabel()
        self.recommend_markdown_title.setFont(feat_font)
        markdown_text_layout.addWidget(self.recommend_markdown_title)
        self.recommend_markdown_desc = QLabel()
        self.recommend_markdown_desc.setWordWrap(True)
        markdown_text_layout.addWidget(self.recommend_markdown_desc)
        markdown_layout.addLayout(markdown_text_layout, 1)
        self.recommend_markdown_btn = QPushButton()
        self.recommend_markdown_btn.setCursor(Qt.PointingHandCursor)
        self.recommend_markdown_btn.clicked.connect(self._open_markdown_plugin)
        markdown_layout.addWidget(
            self.recommend_markdown_btn, 0, Qt.AlignRight | Qt.AlignVCenter)
        content_layout.addWidget(self.recommend_markdown_card)

        self.recommend_askai_card = QWidget()
        style_recommend_card(self.recommend_askai_card)
        askai_layout = QHBoxLayout(self.recommend_askai_card)
        askai_layout.setContentsMargins(12, 10, 12, 10)
        askai_layout.setSpacing(12)
        askai_text_layout = QVBoxLayout()
        askai_text_layout.setContentsMargins(0, 0, 0, 0)
        askai_text_layout.setSpacing(2)
        self.recommend_askai_title = QLabel()
        self.recommend_askai_title.setFont(feat_font)
        askai_text_layout.addWidget(self.recommend_askai_title)
        self.recommend_askai_desc = QLabel()
        self.recommend_askai_desc.setWordWrap(True)
        askai_text_layout.addWidget(self.recommend_askai_desc)
        askai_layout.addLayout(askai_text_layout, 1)
        self.recommend_askai_btn = QPushButton()
        self.recommend_askai_btn.setCursor(Qt.PointingHandCursor)
        self.recommend_askai_btn.clicked.connect(self._open_askai_plugin)
        askai_layout.addWidget(
            self.recommend_askai_btn, 0, Qt.AlignRight | Qt.AlignVCenter)
        content_layout.addWidget(self.recommend_askai_card)

        self.recommend_simple_goal_card = QWidget()
        style_recommend_card(self.recommend_simple_goal_card)
        simple_goal_layout = QHBoxLayout(self.recommend_simple_goal_card)
        simple_goal_layout.setContentsMargins(12, 10, 12, 10)
        simple_goal_layout.setSpacing(12)
        simple_goal_text_layout = QVBoxLayout()
        simple_goal_text_layout.setContentsMargins(0, 0, 0, 0)
        simple_goal_text_layout.setSpacing(2)
        self.recommend_simple_goal_title = QLabel()
        self.recommend_simple_goal_title.setFont(feat_font)
        simple_goal_text_layout.addWidget(self.recommend_simple_goal_title)
        self.recommend_simple_goal_desc = QLabel()
        self.recommend_simple_goal_desc.setWordWrap(True)
        simple_goal_text_layout.addWidget(self.recommend_simple_goal_desc)
        simple_goal_layout.addLayout(simple_goal_text_layout, 1)
        self.recommend_simple_goal_btn = QPushButton()
        self.recommend_simple_goal_btn.setCursor(Qt.PointingHandCursor)
        self.recommend_simple_goal_btn.clicked.connect(
            self._open_simple_goal_plugin)
        simple_goal_layout.addWidget(
            self.recommend_simple_goal_btn, 0, Qt.AlignRight | Qt.AlignVCenter)
        content_layout.addWidget(self.recommend_simple_goal_card)

        self.recommend_booktoast_card = QWidget()
        style_recommend_card(self.recommend_booktoast_card)
        booktoast_layout = QHBoxLayout(self.recommend_booktoast_card)
        booktoast_layout.setContentsMargins(12, 10, 12, 10)
        booktoast_layout.setSpacing(12)
        booktoast_text_layout = QVBoxLayout()
        booktoast_text_layout.setContentsMargins(0, 0, 0, 0)
        booktoast_text_layout.setSpacing(2)
        self.recommend_booktoast_title = QLabel()
        self.recommend_booktoast_title.setFont(feat_font)
        booktoast_text_layout.addWidget(self.recommend_booktoast_title)
        self.recommend_booktoast_desc = QLabel()
        self.recommend_booktoast_desc.setWordWrap(True)
        booktoast_text_layout.addWidget(self.recommend_booktoast_desc)
        booktoast_layout.addLayout(booktoast_text_layout, 1)
        self.recommend_booktoast_btn = QPushButton()
        self.recommend_booktoast_btn.setCursor(Qt.PointingHandCursor)
        self.recommend_booktoast_btn.clicked.connect(self._open_booktoast_plugin)
        booktoast_layout.addWidget(
            self.recommend_booktoast_btn, 0, Qt.AlignRight | Qt.AlignVCenter)
        content_layout.addWidget(self.recommend_booktoast_card)

        self._build_ebbinghaus_card(feat_font)
        content_layout.addWidget(self.recommend_ebbinghaus_card)

        self.recommend_no_updates_card = QWidget()
        style_recommend_card(self.recommend_no_updates_card)
        no_updates_layout = QHBoxLayout(self.recommend_no_updates_card)
        no_updates_layout.setContentsMargins(12, 10, 12, 10)
        no_updates_layout.setSpacing(12)
        no_updates_text_layout = QVBoxLayout()
        no_updates_text_layout.setContentsMargins(0, 0, 0, 0)
        no_updates_text_layout.setSpacing(2)
        self.recommend_no_updates_title = QLabel()
        self.recommend_no_updates_title.setFont(feat_font)
        no_updates_text_layout.addWidget(self.recommend_no_updates_title)
        self.recommend_no_updates_desc = QLabel()
        self.recommend_no_updates_desc.setWordWrap(True)
        no_updates_text_layout.addWidget(self.recommend_no_updates_desc)
        no_updates_layout.addLayout(no_updates_text_layout, 1)
        self.recommend_no_updates_btn = QPushButton()
        self.recommend_no_updates_btn.setCursor(Qt.PointingHandCursor)
        self.recommend_no_updates_btn.clicked.connect(self._open_no_updates_plugin)
        no_updates_layout.addWidget(
            self.recommend_no_updates_btn, 0, Qt.AlignRight | Qt.AlignVCenter)
        content_layout.addWidget(self.recommend_no_updates_card)

        (
            self.recommend_pagelook_card,
            self.recommend_pagelook_title,
            self.recommend_pagelook_desc,
            self.recommend_pagelook_btn,
        ) = self._make_about_link_card(feat_font, PAGELOOK_PLUGIN_URL)
        content_layout.addWidget(self.recommend_pagelook_card)

        self.recommend_note_label = QLabel()
        self.recommend_note_label.setWordWrap(True)
        content_layout.addWidget(self.recommend_note_label)

        self.also_heading_label = QLabel()
        self.also_heading_label.setFont(feat_font)
        content_layout.addWidget(self.also_heading_label)

        self.other_app_cards = []
        for title_key, desc_key, url in NOWTINY_OTHER_APPS:
            card, title, desc, button = self._make_about_link_card(feat_font, url)
            content_layout.addWidget(card)
            self.other_app_cards.append((card, title, desc, button, title_key, desc_key))

        self.recommend_site_link_label = QLabel()
        self.recommend_site_link_label.setWordWrap(True)
        self.recommend_site_link_label.setTextFormat(Qt.RichText)
        self.recommend_site_link_label.setOpenExternalLinks(True)
        content_layout.addWidget(self.recommend_site_link_label)

        self.feedback_link_label = QLabel()
        self.feedback_link_label.setWordWrap(True)
        self.feedback_link_label.setTextFormat(Qt.RichText)
        self.feedback_link_label.setOpenExternalLinks(True)
        content_layout.addWidget(self.feedback_link_label)

        content_layout.addStretch(1)
        scroll.setWidget(content)
        layout.addWidget(scroll)

        layout.addWidget(make_section_divider(self))
        self.button_box = QDialogButtonBox(QDialogButtonBox.Ok)
        self.button_box.accepted.connect(self.accept)
        layout.addWidget(self.button_box)
        apply_dialog_stylesheet(self)
        self.resize(self._about_dialog_size())

    def apply_translations(self):
        self.setWindowTitle(_('About Chinese Conversion · 简繁转换'))
        self.title_label.setText(_('Plugin catalog name'))
        self.version_label.setText(_('Version: {}').format(PLUGIN_VERSION))
        self.latest_update_label.setText(_('About latest update').format(
            date=PLUGIN_ABOUT_LAST_UPDATED, note=_('About whats new')))
        self.first_run_ui_lang_label.setText(_('Interface Language:'))
        ui_lang_idx = self.first_run_ui_lang_combo.currentIndex()
        self.first_run_ui_lang_combo.blockSignals(True)
        self.first_run_ui_lang_combo.clear()
        self.first_run_ui_lang_combo.addItems(ui_language_combo_items())
        self.first_run_ui_lang_combo.setCurrentIndex(
            normalize_ui_language(ui_lang_idx))
        self.first_run_ui_lang_combo.blockSignals(False)
        self.first_run_intro_label.setText(_('About welcome first run'))
        self.description_label.setText(_('Plugin description'))
        self.mobile_read_link_label.setText('{} · {}'.format(
            _('About MobileRead link').format(url=PLUGIN_RELEASE_THREAD_URL),
            _('About recent updates link').format(url=plugin_whats_new_url())))
        self.section_divider_label.setText(_('About section divider'))
        self.recommend_heading_label.setText(_('About recommendations heading'))
        self.recommend_markdown_title.setText(_('About recommendation Markdown title'))
        self.recommend_markdown_desc.setText(_('About recommendation Markdown desc'))
        self.recommend_markdown_btn.setText(_('About recommendation Open button'))
        self.recommend_askai_title.setText(_('About recommendation Ask AI title'))
        self.recommend_askai_desc.setText(_('About recommendation Ask AI desc'))
        self.recommend_askai_btn.setText(_('About recommendation Open button'))
        self.recommend_simple_goal_title.setText(_(
            'About recommendation Simple Goal title'))
        self.recommend_simple_goal_desc.setText(_(
            'About recommendation Simple Goal desc'))
        self.recommend_simple_goal_btn.setText(_(
            'About recommendation Open button'))
        self.recommend_booktoast_title.setText(_(
            'About recommendation Booktoast title'))
        self.recommend_booktoast_desc.setText(_(
            'About recommendation Booktoast desc'))
        self.recommend_booktoast_btn.setText(_(
            'About recommendation Open button'))
        self.recommend_ebbinghaus_title.setText(_(
            'About recommendation Ebbinghaus title'))
        self.recommend_ebbinghaus_desc.setText(_(
            'About recommendation Ebbinghaus desc'))
        self.recommend_ebbinghaus_btn.setText(_(
            'About recommendation Open button'))
        self._refresh_ebbinghaus_unread_dot()
        self.recommend_no_updates_title.setText(_(
            'About recommendation No Updates title'))
        self.recommend_no_updates_desc.setText(_(
            'About recommendation No Updates desc'))
        self.recommend_no_updates_btn.setText(_(
            'About recommendation Open button'))
        self.recommend_pagelook_title.setText(_(
            'About recommendation Pagelook title'))
        self.recommend_pagelook_desc.setText(_(
            'About recommendation Pagelook desc'))
        self.recommend_pagelook_btn.setText(_(
            'About recommendation Open button'))
        self.recommend_note_label.setText(_('About MobileRead note'))
        self.also_heading_label.setText(_('About also from Nowtiny'))
        app_store_label = _('About recommendation App Store button')
        for card, title, desc, button, title_key, desc_key in self.other_app_cards:
            title.setText(_(title_key))
            desc.setText(_(desc_key))
            button.setText(app_store_label)
            style_recommend_card(card)
        self.recommend_site_link_label.setText(
            _('About recommendations site link').format(url=NOWTINY_SITE_URL))
        self.feedback_link_label.setText(
            _('About Xiaohongshu feedback link').format(url=XIAOHONGSHU_FEEDBACK_URL))
        style_recommend_card(self.recommend_markdown_card)
        style_recommend_card(self.recommend_askai_card)
        style_recommend_card(self.recommend_simple_goal_card)
        style_recommend_card(self.recommend_booktoast_card)
        style_recommend_card(self.recommend_ebbinghaus_card)
        self._refresh_ebbinghaus_unread_dot()
        style_recommend_card(self.recommend_no_updates_card)
        style_recommend_card(self.recommend_pagelook_card)
        show_full_about = not self.first_run
        show_feedback_link = show_full_about and get_ui_language() == UI_LANG_ZH_CN
        self.first_run_lang_row.setVisible(self.first_run)
        self.first_run_intro_label.setVisible(self.first_run)
        self.description_label.setVisible(show_full_about)
        self.latest_update_gap.setVisible(show_full_about)
        self.latest_update_label.setVisible(show_full_about)
        self.mobile_read_link_label.setVisible(show_full_about)
        self.section_divider_label.setVisible(show_full_about)
        self.recommend_heading_label.setVisible(show_full_about)
        self.recommend_markdown_card.setVisible(show_full_about)
        self.recommend_askai_card.setVisible(show_full_about)
        self.recommend_simple_goal_card.setVisible(show_full_about)
        self.recommend_booktoast_card.setVisible(show_full_about)
        self.recommend_ebbinghaus_card.setVisible(show_full_about)
        self.recommend_no_updates_card.setVisible(show_full_about)
        self.recommend_pagelook_card.setVisible(show_full_about)
        self.recommend_note_label.setVisible(show_full_about)
        self.also_heading_label.setVisible(show_full_about)
        for card, _title, _desc, _button, _title_key, _desc_key in self.other_app_cards:
            card.setVisible(show_full_about)
        self.recommend_site_link_label.setVisible(show_full_about)
        self.feedback_link_label.setVisible(show_feedback_link)
        ok_btn = self.button_box.button(QDialogButtonBox.Ok)
        if ok_btn is not None:
            ok_btn.setText(_('Got it'))

    def _about_update_seen_key(self):
        return '{}|{}'.format(PLUGIN_VERSION, PLUGIN_ABOUT_LAST_UPDATED)

    def _mark_about_checked(self):
        '''Opening the full About page counts as reading the latest update.'''
        if self.first_run:
            return
        self.prefs['about_latest_update_seen_version'] = (
            self._about_update_seen_key())
        self.prefs[EBBINGHAUS_CARD_SEEN_PREF] = True
        self.prefs.commit()
        self._refresh_ebbinghaus_unread_dot()
        refresh = getattr(self.parent(), 'refresh_about_unread_dot', None)
        if callable(refresh):
            refresh()

    def accept(self):
        self._mark_about_checked()
        QDialog.accept(self)

    def _on_first_run_ui_language_changed(self, index):
        lang_index = normalize_ui_language(index)
        self.prefs['ui_language'] = lang_index
        self.prefs.commit()
        set_ui_language(lang_index)
        self.apply_translations()

    def _open_markdown_plugin(self):
        open_url(QUrl(NOWTINY_PLUGIN_MARKDOWN_URL))

    def _open_askai_plugin(self):
        open_url(QUrl(NOWTINY_PLUGIN_ASKAI_URL))

    def _open_simple_goal_plugin(self):
        open_url(QUrl(NOWTINY_PLUGIN_SIMPLE_GOAL_URL))

    def _open_booktoast_plugin(self):
        open_url(QUrl(BOOKTOAST_PLUGIN_URL))

    def _open_no_updates_plugin(self):
        open_url(QUrl(NO_UPDATES_PLUGIN_URL))

    def _about_dialog_size(self):
        size = ABOUT_DIALOG_FIRST_RUN_SIZE if self.first_run else ABOUT_DIALOG_SIZE
        screen = QApplication.primaryScreen()
        if screen is None:
            return size
        avail = screen.availableGeometry()
        return QSize(
            min(size.width(), max(480, avail.width() - SCREEN_FIT_MARGIN * 2)),
            min(size.height(), max(
                480, avail.height() - SCREEN_FIT_TITLE_BAR - SCREEN_FIT_MARGIN * 2)),
        )

    def _build_ebbinghaus_card(self, title_font):
        card = QWidget()
        style_recommend_card(card)
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(12, 10, 12, 10)
        card_layout.setSpacing(8)

        self.recommend_ebbinghaus_banner = QLabel()
        self.recommend_ebbinghaus_banner.setAlignment(Qt.AlignCenter)
        self.recommend_ebbinghaus_banner.setCursor(Qt.PointingHandCursor)
        self.recommend_ebbinghaus_banner.setSizePolicy(
            QSizePolicy.Fixed, QSizePolicy.Fixed)
        self.recommend_ebbinghaus_banner.setFixedSize(
            EBBINGHAUS_BANNER_WIDTH, EBBINGHAUS_BANNER_HEIGHT)
        self.recommend_ebbinghaus_banner.mousePressEvent = (
            lambda _event: self._open_ebbinghaus_plugin())
        self._ebbinghaus_banner_source = self._load_ebbinghaus_banner_source()
        if self._ebbinghaus_banner_source is None:
            self.recommend_ebbinghaus_banner.hide()
        else:
            self._apply_ebbinghaus_banner()
        card_layout.addWidget(
            self.recommend_ebbinghaus_banner, 0, Qt.AlignHCenter)

        row = QHBoxLayout()
        row.setContentsMargins(0, 0, 0, 0)
        row.setSpacing(12)
        text_layout = QVBoxLayout()
        text_layout.setContentsMargins(0, 0, 0, 0)
        text_layout.setSpacing(2)
        self.recommend_ebbinghaus_title = QLabel()
        self.recommend_ebbinghaus_title.setFont(title_font)
        text_layout.addWidget(self.recommend_ebbinghaus_title)
        self.recommend_ebbinghaus_desc = QLabel()
        self.recommend_ebbinghaus_desc.setWordWrap(True)
        text_layout.addWidget(self.recommend_ebbinghaus_desc)
        row.addLayout(text_layout, 1)
        self.recommend_ebbinghaus_btn = QPushButton()
        self.recommend_ebbinghaus_btn.setCursor(Qt.PointingHandCursor)
        self.recommend_ebbinghaus_btn.clicked.connect(self._open_ebbinghaus_plugin)
        row.addWidget(
            self.recommend_ebbinghaus_btn, 0, Qt.AlignRight | Qt.AlignVCenter)
        card_layout.addLayout(row)

        self.recommend_ebbinghaus_unread_dot = QWidget(card)
        self.recommend_ebbinghaus_unread_dot.setFixedSize(10, 10)
        self.recommend_ebbinghaus_unread_dot.hide()
        try:
            transparent = Qt.WidgetAttribute.WA_TransparentForMouseEvents
        except AttributeError:
            transparent = Qt.WA_TransparentForMouseEvents
        self.recommend_ebbinghaus_unread_dot.setAttribute(transparent, True)
        self.recommend_ebbinghaus_unread_dot.raise_()
        card.installEventFilter(self)
        self.recommend_ebbinghaus_card = card

    def _load_ebbinghaus_banner_source(self):
        raw = None
        path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            EBBINGHAUS_BANNER_RESOURCE)
        try:
            with open(path, 'rb') as fh:
                raw = fh.read()
        except Exception:
            raw = None
        if not raw:
            try:
                raw = get_resources(EBBINGHAUS_BANNER_RESOURCE)  # noqa: F821
            except Exception:
                raw = None
        if not raw:
            return None
        pixmap = QPixmap()
        if not pixmap.loadFromData(raw) or pixmap.isNull():
            return None
        return pixmap

    def _apply_ebbinghaus_banner(self):
        source = getattr(self, '_ebbinghaus_banner_source', None)
        label = getattr(self, 'recommend_ebbinghaus_banner', None)
        card = getattr(self, 'recommend_ebbinghaus_card', None)
        if source is None or label is None:
            return
        # Keep the banner at its native size so the About page stays
        # within the window and does not scroll sideways.
        width = EBBINGHAUS_BANNER_WIDTH
        if card is not None and card.width() > 40:
            width = min(width, max(160, card.width() - 24))
        height = max(1, int(round(
            width * float(EBBINGHAUS_BANNER_HEIGHT) / EBBINGHAUS_BANNER_WIDTH)))
        dpr = 1.0
        try:
            dpr = float(self.devicePixelRatioF())
        except Exception:
            pass
        phys_w = max(1, int(round(width * dpr)))
        scaled = source.scaledToWidth(phys_w, Qt.SmoothTransformation)
        try:
            scaled.setDevicePixelRatio(dpr)
        except Exception:
            pass
        label.setFixedSize(width, height)
        label.setPixmap(scaled)

    def _ebbinghaus_card_unseen(self):
        return not bool(self.prefs.get(EBBINGHAUS_CARD_SEEN_PREF, False))

    def _refresh_ebbinghaus_unread_dot(self):
        dot = getattr(self, 'recommend_ebbinghaus_unread_dot', None)
        if dot is None:
            return
        show = (not self.first_run) and self._ebbinghaus_card_unseen()
        dot.setVisible(show)
        if show:
            dot.setStyleSheet(
                'background-color: #e53935; border-radius: 5px; border: none;')
            self._position_ebbinghaus_unread_dot()

    def _position_ebbinghaus_unread_dot(self):
        card = getattr(self, 'recommend_ebbinghaus_card', None)
        dot = getattr(self, 'recommend_ebbinghaus_unread_dot', None)
        if card is None or dot is None:
            return
        dot.move(max(0, card.width() - dot.width() - 8), 8)
        dot.raise_()

    def _open_ebbinghaus_plugin(self, _checked=False):
        open_url(QUrl(EBBINGHAUS_PLUGIN_URL))

    def eventFilter(self, obj, event):
        if obj is getattr(self, 'recommend_ebbinghaus_card', None):
            try:
                resize_ev = QEvent.Type.Resize
                show_ev = QEvent.Type.Show
            except AttributeError:
                resize_ev = QEvent.Resize
                show_ev = QEvent.Show
            if event.type() in (resize_ev, show_ev):
                self._apply_ebbinghaus_banner()
                self._position_ebbinghaus_unread_dot()
        return QDialog.eventFilter(self, obj, event)

    def _make_about_link_card(self, title_font, url):
        card = QWidget()
        style_recommend_card(card)
        row = QHBoxLayout(card)
        row.setContentsMargins(12, 10, 12, 10)
        row.setSpacing(12)
        text_layout = QVBoxLayout()
        text_layout.setContentsMargins(0, 0, 0, 0)
        text_layout.setSpacing(2)
        title = QLabel()
        title.setFont(title_font)
        text_layout.addWidget(title)
        desc = QLabel()
        desc.setWordWrap(True)
        text_layout.addWidget(desc)
        row.addLayout(text_layout, 1)
        button = QPushButton()
        button.setCursor(Qt.PointingHandCursor)
        button.setProperty('store_url', url)
        button.clicked.connect(self._open_other_app)
        row.addWidget(button, 0, Qt.AlignRight | Qt.AlignVCenter)
        return card, title, desc, button

    def _open_other_app(self, _checked=False):
        button = self.sender()
        if button is None:
            return
        open_url(QUrl(str(button.property('store_url'))))

    def mark_first_run_complete(self):
        if self.first_run:
            # Ensure the last selected UI language is persisted on close.
            lang_index = normalize_ui_language(
                self.first_run_ui_lang_combo.currentIndex())
            self.prefs['ui_language'] = lang_index
            self.prefs['about_shown'] = True
            self.prefs.commit()
            set_ui_language(lang_index)


class ConversionDialog(Dialog):
    # Preference behavior contract:
    # 1) Before any successful run is saved (has_user_preferences=False),
    #    UI language changes apply localized recommended defaults.
    # 2) After at least one successful run (has_user_preferences=True),
    #    switching to a different UI language shows that language's
    #    recommended defaults (temporary preview behavior).
    # 3) When switching back to the saved preference language
    #    (prefs['ui_language']), the full saved preference profile is restored.
    # 4) The saved preference profile is updated only when the user confirms
    #    processing (savePrefs), so casual UI language browsing does not
    #    overwrite user defaults.
    def __init__(self, parent, prefs, punc_dict, default_omitted_puncuation,
                 force_entire_book=False, book_font_scan_path=None,
                 start_minimal=False):
        self.prefs = prefs
        self.parent = parent
        self.force_entire_book = force_entire_book
        self.book_font_scan_path = book_font_scan_path
        self.start_minimal = bool(start_minimal)
        self.minimal_mode = False
        self._book_font_scan_info = None
        self._script_detect_kind = None
        self._writing_mode_kind = None
        Dialog.__init__(self, _('Chinese Conversion'), 'chinese_conversion_dialog', parent)
        self.punctuation_dialog = PuncuationDialog(self.parent, self.prefs, punc_dict, default_omitted_puncuation)
        if self.force_entire_book:
            self.setMinimumSize(LIBRARY_CONVERSION_DIALOG_SIZE)

    def showEvent(self, event):
        super().showEvent(event)
        schedule_dialog_screen_fit(self)

    def sizeHint(self):
        if self.force_entire_book:
            return LIBRARY_CONVERSION_DIALOG_SIZE
        return QSize(640, 620)

    def _init_quote_strings(self):
        self.quote_for_trad_target = _('Update quotes: “ ”,‘ ’ -> 「 」,『 』')
        self.quote_for_simp_target = _('Update quotes: 「 」,『 』 -> “ ”,‘ ’')

    def setup_ui(self):

##        print('Dialog preferences')
##        print(self.prefs['input_source'])           # 0=whole book, 1=current file, 2=selected text
##
##        print(self.prefs['conversion_type'])        # 0=No change, 1=trad->simp, 2=simp->trad, 3=trad->trad
##        print(self.prefs['input_locale'])           # 0=Mainland, 1=Hong Kong, 2=Taiwan 3=Japan
##        print(self.prefs['output_locale'])          # 0=Mainland, 1=Hong Kong, 2=Taiwan 3=Japan
##        print(self.prefs['use_target_phrases'])     # True/False
##
##        print(self.prefs['quotation_type'])         # 0=No change, 1=Western, 2=East Asian
##
##        print(self.prefs['output_orientation'])     # 0=No change, 1=Horizontal, 2=Vertical
##
##        print(self.prefs['punc_omits'])             # Horizontal mark string in horizontal/vertical
##                                                    # dictionary pairs that is NOT to be used. No
##                                                    # space between marks in string.

        apply_ui_language_from_prefs(self.prefs)
        self._init_quote_strings()
        self.input_locale_user_set = bool(self.prefs.get('input_locale_user_set', False))
        self.output_locale_user_set = bool(self.prefs.get('output_locale_user_set', False))
        self.output_orientation_user_set = bool(self.prefs.get('output_orientation_user_set', False))
        self.symbol_profile_user_set = bool(self.prefs.get('symbol_profile_user_set', False))

        # Create layout for entire dialog
        layout = QVBoxLayout(self)
        self.setLayout(layout)
        configure_layout(layout, 'dialog')

        lang_layout = QHBoxLayout()
        configure_layout(lang_layout, 'form')
        layout.addLayout(lang_layout)
        self.ui_lang_label = QLabel(_('Interface Language:'))
        configure_form_label(self.ui_lang_label)
        lang_layout.addWidget(self.ui_lang_label)
        self.ui_lang_combo = NoWheelComboBox()
        self.ui_lang_combo.addItems(ui_language_combo_items())
        self.ui_lang_combo.setCurrentIndex(
            normalize_ui_language(self.prefs.get(
                'ui_language', detect_calibre_ui_language())))
        self.ui_lang_combo.currentIndexChanged.connect(self.on_ui_language_changed)
        lang_layout.addWidget(self.ui_lang_combo, 1)

        self.scrollArea = QScrollArea(self)
        polish_scroll_area(self.scrollArea)
        self.scrollArea.setWidgetResizable(True)

        self.scrollContentWidget = QWidget(self.scrollArea)
        self.scrollArea.setWidget(self.scrollContentWidget)
        widgetLayout = QVBoxLayout(self.scrollContentWidget)
        configure_layout(widgetLayout, 'sections')
        widgetLayout.setAlignment(
            Qt.AlignmentFlag.AlignTop if hasattr(Qt, 'AlignmentFlag') else Qt.AlignTop)

        layout.addWidget(self.scrollArea, stretch=1)

        # Section order: primary (direction + characters) → secondary (scope) → advanced (quotes/punctuation)
        self.text_direction_group_box, text_direction_group_box_layout = build_section_group(
            self, _('Text Direction:'))
        text_direction_policy = self.text_direction_group_box.sizePolicy()
        text_direction_policy.setVerticalPolicy(QSizePolicy.Maximum)
        self.text_direction_group_box.setSizePolicy(text_direction_policy)
        widgetLayout.addWidget(self.text_direction_group_box)
        self.text_direction_group, text_direction_tile_layout, text_direction_buttons = (
            build_text_direction_tiles(
                self,
                [_('No Change'), _('Horizontal (short)'), _('Vertical (short)')],
                ids=[0, 1, 2],
                tooltips=[_('Keep original layout'), _('Horizontal'), _('Vertical')],
            )
        )
        text_direction_group_box_layout.addLayout(text_direction_tile_layout)
        (self.text_dir_no_change_button,
         self.text_dir_horizontal_button,
         self.text_dir_vertical_button) = text_direction_buttons
        self.text_direction_group.buttonClicked.connect(self._on_text_direction_clicked)

        self.writing_mode_help = QLabel()
        self.writing_mode_help.setWordWrap(True)
        self.writing_mode_help.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.writing_mode_help)
        self.writing_mode_help.setStyleSheet(
            self.writing_mode_help.styleSheet() + ' padding-top: 0px; padding-bottom: 0px;')
        self.writing_mode_help_row = help_text_row(self, self.writing_mode_help)
        self.writing_mode_help_row.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        text_direction_group_box_layout.addWidget(self.writing_mode_help_row)
        self._update_writing_mode_hint_text()

        self.operation_group_box, operation_group_box_layout = build_section_group(
            self, _('Conversion Direction'))
        operation_policy = self.operation_group_box.sizePolicy()
        operation_policy.setVerticalPolicy(QSizePolicy.Maximum)
        self.operation_group_box.setSizePolicy(operation_policy)
        widgetLayout.addWidget(self.operation_group_box)
        self.operation_group, operation_radio_layout, operation_buttons = build_radio_group(
            self,
            [
                _('No Conversion'),
                _('Traditional to Simplified'),
                _('Simplified to Traditional'),
                _('Traditional to Traditional'),
            ],
        )
        (self.no_conversion_button,
         self.trad_to_simp_button,
         self.simp_to_trad_button,
         self.trad_to_trad_button) = operation_buttons
        operation_group_box_layout.addLayout(operation_radio_layout)

        self.script_detect_help = QLabel()
        self.script_detect_help.setWordWrap(True)
        self.script_detect_help.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.script_detect_help)
        self.script_detect_help.setStyleSheet(
            self.script_detect_help.styleSheet() + ' padding-top: 0px; padding-bottom: 0px;')
        self.script_detect_help_row = help_text_row(self, self.script_detect_help)
        self.script_detect_help_row.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        operation_group_box_layout.addWidget(self.script_detect_help_row)
        self._update_script_detect_hint_text()
        self._refresh_script_detect()
        self._update_script_detect_hint_text()
        self._update_writing_mode_hint_text()

        self.trad_to_trad_help = QLabel()
        self.trad_to_trad_help.setWordWrap(True)
        self.trad_to_trad_help.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.trad_to_trad_help)
        self.trad_to_trad_help.setStyleSheet(
            self.trad_to_trad_help.styleSheet() + ' padding-top: 0px; padding-bottom: 0px;')
        self.trad_to_trad_help_row = help_text_row(self, self.trad_to_trad_help)
        self.trad_to_trad_help_row.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        operation_group_box_layout.addWidget(self.trad_to_trad_help_row)
        self._update_trad_to_trad_help_text()
        self.operation_group.buttonClicked.connect(self.on_op_button_clicked)

        self.style_group_box = QGroupBox(_('Language Styles'))
        style_group_policy = self.style_group_box.sizePolicy()
        style_group_policy.setVerticalPolicy(QSizePolicy.Maximum)
        self.style_group_box.setSizePolicy(style_group_policy)
        widgetLayout.addWidget(self.style_group_box)
        style_group_box_layout = QVBoxLayout()
        configure_layout(style_group_box_layout, 'section')
        self.style_group_box.setLayout(style_group_box_layout)

        input_layout = QHBoxLayout()
        configure_layout(input_layout, 'form')
        style_group_box_layout.addLayout(input_layout)
        self.input_region_label = QLabel(_('Input:'))
        configure_form_label(self.input_region_label)
        input_layout.addWidget(self.input_region_label)
        self.input_combo = NoWheelComboBox()
        input_layout.addWidget(self.input_combo, 1)
        self.input_combo.addItems([_('Mainland'), _('Hong Kong'), _('Taiwan'), _('Japanese Kanji')])
        self.input_combo.currentIndexChanged.connect(self._on_locale_changed)
        self.input_combo.activated.connect(self._mark_input_locale_user_set)

        output_layout = QHBoxLayout()
        configure_layout(output_layout, 'form')
        style_group_box_layout.addLayout(output_layout)
        self.output_region_label = QLabel(_('Output:'))
        configure_form_label(self.output_region_label)
        output_layout.addWidget(self.output_region_label)
        self.output_combo = NoWheelComboBox()
        output_layout.addWidget(self.output_combo, 1)
        self.output_combo.addItems([_('Mainland'), _('Hong Kong'), _('Taiwan'), _('Japanese Kanji')])
        self.output_combo.currentIndexChanged.connect(self._on_locale_changed)
        self.output_combo.activated.connect(self._mark_output_locale_user_set)

        self.use_target_phrases = QCheckBox(_('Use output target phrases if possible'))
        style_group_box_layout.addWidget(self.use_target_phrases)
        self.use_target_phrases_help = QLabel()
        self.use_target_phrases_help.setWordWrap(True)
        self.use_target_phrases_help.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.use_target_phrases_help)
        self.use_target_phrases_help_row = help_text_row(self, self.use_target_phrases_help)
        self.use_target_phrases_help_row.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        style_group_box_layout.addWidget(self.use_target_phrases_help_row)
        self._update_target_phrases_help_text()
        self.use_target_phrases.stateChanged.connect(self._on_use_target_phrases_changed)

        self.use_jieba_segmentation = QCheckBox(_('Use Jieba segmentation (experimental)'))
        style_group_box_layout.addWidget(self.use_jieba_segmentation)
        self.use_jieba_segmentation_help = QLabel()
        self.use_jieba_segmentation_help.setWordWrap(True)
        self.use_jieba_segmentation_help.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.use_jieba_segmentation_help)
        self.use_jieba_segmentation_help_row = help_text_row(self, self.use_jieba_segmentation_help)
        self.use_jieba_segmentation_help_row.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        style_group_box_layout.addWidget(self.use_jieba_segmentation_help_row)
        self._update_jieba_segmentation_help_text()
        self.use_jieba_segmentation.stateChanged.connect(self._on_use_jieba_segmentation_changed)

        self.opencc_dict_version_label = QLabel()
        self.opencc_dict_version_label.setWordWrap(True)
        self.opencc_dict_version_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.opencc_dict_version_label)
        style_group_box_layout.addWidget(self.opencc_dict_version_label)

        self.use_mediawiki_zhconv = QCheckBox(_('MediaWiki post-processing'))
        style_group_box_layout.addWidget(self.use_mediawiki_zhconv)
        self.use_mediawiki_zhconv_help = QLabel()
        self.use_mediawiki_zhconv_help.setWordWrap(True)
        self.use_mediawiki_zhconv_help.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.use_mediawiki_zhconv_help)
        self.use_mediawiki_zhconv_help_row = help_text_row(self, self.use_mediawiki_zhconv_help)
        self.use_mediawiki_zhconv_help_row.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        style_group_box_layout.addWidget(self.use_mediawiki_zhconv_help_row)
        self._update_mediawiki_zhconv_help_text()
        self.use_mediawiki_zhconv.stateChanged.connect(self._on_use_mediawiki_zhconv_changed)

        source_group=QButtonGroup(self)
        self.book_source_button = QRadioButton(_('Entire eBook'))
        self.file_source_button = QRadioButton(_('Current File'))
        self.seltext_source_button = QRadioButton(_('Tagged Text in Current File'))
        self.seltext_source_button.setToolTip(_('“Tagged Text” is bracketed by <!--PI_SELTEXT_START--> and <!--PI_SELTEXT_END-->'))
        source_group.addButton(self.book_source_button)
        source_group.addButton(self.file_source_button)
        source_group.addButton(self.seltext_source_button)
        self.source_group_box = QGroupBox(_('Source'))
        if not self.force_entire_book:
            source_group_policy = self.source_group_box.sizePolicy()
            source_group_policy.setVerticalPolicy(QSizePolicy.Maximum)
            self.source_group_box.setSizePolicy(source_group_policy)
            widgetLayout.addWidget(self.source_group_box)
            source_group_box_layout = QVBoxLayout()
            configure_layout(source_group_box_layout, 'radio')
            self.source_group_box.setLayout(source_group_box_layout)
            source_group_box_layout.addWidget(self.book_source_button)
            source_group_box_layout.addWidget(self.file_source_button)
            source_group_box_layout.addWidget(self.seltext_source_button)

        self.advanced_group_box = QGroupBox(_('Advanced options'))
        advanced_group_policy = self.advanced_group_box.sizePolicy()
        advanced_group_policy.setVerticalPolicy(QSizePolicy.Maximum)
        self.advanced_group_box.setSizePolicy(advanced_group_policy)
        widgetLayout.addWidget(self.advanced_group_box)
        advanced_group_box_layout = QVBoxLayout()
        configure_layout(advanced_group_box_layout, 'section')
        self.advanced_group_box.setLayout(advanced_group_box_layout)

        # --- Language symbols ---
        self.quotation_heading = QLabel(_('Quotation Marks'))
        style_subheading_label(self.quotation_heading)
        self.quotation_heading.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.quotation_heading)

        self.quotation_example_row, self.quotation_example_card = build_example_preview_card(
            self, title=_('Example'), interactive=True)
        self.quotation_example_row.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.quotation_example_row)
        self.quotation_example_card.clicked.connect(self._on_quotation_example_clicked)

        self.quotation_marks_help = QLabel()
        self.quotation_marks_help.setWordWrap(True)
        self.quotation_marks_help.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.quotation_marks_help)
        self.quotation_marks_help_row = help_text_row(self, self.quotation_marks_help)
        self.quotation_marks_help_row.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.quotation_marks_help_row)

        quotation_group = QButtonGroup(self)
        self.quotation_no_change_button = QRadioButton(_('No Change'))
        quotation_group.addButton(self.quotation_no_change_button)
        self.quotation_trad_to_simp_button = QRadioButton(self.quote_for_simp_target)
        quotation_group.addButton(self.quotation_trad_to_simp_button)
        self.quotation_simp_to_trad_button = QRadioButton(self.quote_for_trad_target)
        quotation_group.addButton(self.quotation_simp_to_trad_button)
        advanced_group_box_layout.addWidget(self.quotation_no_change_button)
        advanced_group_box_layout.addWidget(self.quotation_simp_to_trad_button)
        advanced_group_box_layout.addWidget(self.quotation_trad_to_simp_button)
        self.quotation_no_change_button.toggled.connect(self._on_quotation_option_changed)
        self.quotation_trad_to_simp_button.toggled.connect(self._on_quotation_option_changed)
        self.quotation_simp_to_trad_button.toggled.connect(self._on_quotation_option_changed)
        self.quotation_no_change_button.clicked.connect(self._mark_symbol_profile_user_set)
        self.quotation_trad_to_simp_button.clicked.connect(self._mark_symbol_profile_user_set)
        self.quotation_simp_to_trad_button.clicked.connect(self._mark_symbol_profile_user_set)

        punctuation_layout = QHBoxLayout()
        configure_layout(punctuation_layout, 'form')
        advanced_group_box_layout.addLayout(punctuation_layout)
        self.update_punctuation = QCheckBox(_('Update punctuation'))
        punctuation_layout.addWidget(self.update_punctuation)
        self.update_punctuation.stateChanged.connect(self.update_gui)
        self.update_punctuation.clicked.connect(self._mark_symbol_profile_user_set)
        self.punc_settings_btn = QPushButton()
        self.punc_settings_btn.setText(_('Settings...'))
        punctuation_layout.addStretch(1)
        punctuation_layout.addWidget(self.punc_settings_btn)
        self.punc_settings_btn.clicked.connect(self.punc_settings_btn_clicked)
        self.punctuation_dialog = None

        # --- Output and fonts ---
        self.output_fonts_heading = QLabel(_('Output and fonts'))
        style_subheading_label(self.output_fonts_heading, section_break=True)
        self.output_fonts_heading.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.output_fonts_heading)

        self.include_metadata = QCheckBox(_('Include metadata'))
        advanced_group_box_layout.addWidget(self.include_metadata)
        self.include_metadata_help = QLabel()
        self.include_metadata_help.setWordWrap(True)
        self.include_metadata_help.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.include_metadata_help)
        self.include_metadata_help_row = help_text_row(self, self.include_metadata_help)
        self.include_metadata_help_row.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.include_metadata_help_row)

        cjk_font_layout = QHBoxLayout()
        configure_layout(cjk_font_layout, 'form')
        advanced_group_box_layout.addLayout(cjk_font_layout)
        self.cjk_font_policy_label = QLabel(_('CJK font policy'))
        configure_form_label(self.cjk_font_policy_label)
        cjk_font_layout.addWidget(self.cjk_font_policy_label)
        self.cjk_font_policy_combo = NoWheelComboBox()
        self._populate_cjk_font_policy_combo()
        self.cjk_font_policy_combo.currentIndexChanged.connect(
            self._update_cjk_font_policy_help_text)
        cjk_font_layout.addWidget(self.cjk_font_policy_combo, 1)
        self.cjk_font_policy_help = QLabel()
        self.cjk_font_policy_help.setWordWrap(True)
        self.cjk_font_policy_help.setSizePolicy(
            QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.cjk_font_policy_help)
        self.cjk_font_policy_help_row = help_text_row(
            self, self.cjk_font_policy_help)
        self.cjk_font_policy_help_row.setSizePolicy(
            QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.cjk_font_policy_help_row)
        self._refresh_book_font_scan()

        self.suffix_example_row, self.suffix_example_card = build_example_preview_card(
            self, title=_('Example'), interactive=True)
        self.suffix_example_row.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.suffix_example_row)
        self.suffix_example_card.clicked.connect(self._on_suffix_example_clicked)
        suffix_timestamp_layout = QHBoxLayout()
        configure_layout(suffix_timestamp_layout, 'form')
        advanced_group_box_layout.addLayout(suffix_timestamp_layout)
        self.suffix_timestamp_format_label = QLabel(_('Suffix timestamp format'))
        configure_form_label(self.suffix_timestamp_format_label)
        suffix_timestamp_layout.addWidget(self.suffix_timestamp_format_label)
        self.suffix_timestamp_format_combo = NoWheelComboBox()
        self._populate_suffix_timestamp_format_combo()
        self.suffix_timestamp_format_combo.currentIndexChanged.connect(
            self._on_suffix_timestamp_format_changed)
        suffix_timestamp_layout.addWidget(self.suffix_timestamp_format_combo, 1)
        self.suffix_timestamp_format_row = suffix_timestamp_layout
        self.append_conversion_suffix_help = QLabel()
        self.append_conversion_suffix_help.setWordWrap(True)
        self.append_conversion_suffix_help.setSizePolicy(
            QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.append_conversion_suffix_help)
        self.append_conversion_suffix_help_row = help_text_row(
            self, self.append_conversion_suffix_help)
        self.append_conversion_suffix_help_row.setSizePolicy(
            QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(
            self.append_conversion_suffix_help_row)
        self.suffix_timestamp_format_label.setVisible(self.force_entire_book)
        self.suffix_timestamp_format_combo.setVisible(self.force_entire_book)
        self.append_conversion_suffix_help_row.setVisible(self.force_entire_book)
        self.suffix_example_row.setVisible(self.force_entire_book)

        self.use_conversion_date = QCheckBox(_('Use conversion date for new book'))
        advanced_group_box_layout.addWidget(self.use_conversion_date)
        self.use_conversion_date_help = QLabel()
        self.use_conversion_date_help.setWordWrap(True)
        self.use_conversion_date_help.setSizePolicy(
            QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.use_conversion_date_help)
        self.use_conversion_date_help_row = help_text_row(
            self, self.use_conversion_date_help)
        self.use_conversion_date_help_row.setSizePolicy(
            QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.use_conversion_date_help_row)
        self.use_conversion_date.setVisible(self.force_entire_book)
        self.use_conversion_date_help_row.setVisible(self.force_entire_book)

        self.store_conversion_info_in_comments = QCheckBox(_(
            'Store conversion info in Comments'))
        advanced_group_box_layout.addWidget(self.store_conversion_info_in_comments)
        self.store_conversion_info_in_comments_help = QLabel()
        self.store_conversion_info_in_comments_help.setWordWrap(True)
        self.store_conversion_info_in_comments_help.setTextFormat(Qt.PlainText)
        self.store_conversion_info_in_comments_help.setAlignment(
            Qt.AlignLeft | Qt.AlignTop)
        self.store_conversion_info_in_comments_help.setSizePolicy(
            QSizePolicy.Expanding, QSizePolicy.Maximum)
        preview_font = self.store_conversion_info_in_comments_help.font()
        if preview_font.pointSize() > 0:
            preview_font.setPointSize(max(9, preview_font.pointSize() - 1))
            self.store_conversion_info_in_comments_help.setFont(preview_font)
        style_help_label(self.store_conversion_info_in_comments_help)
        self.store_conversion_info_in_comments_help_row = help_text_row(
            self, self.store_conversion_info_in_comments_help)
        self.store_conversion_info_in_comments_help_row.setSizePolicy(
            QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(
            self.store_conversion_info_in_comments_help_row)
        self.store_conversion_info_in_comments.toggled.connect(
            self._update_conversion_info_comments_preview)
        self.store_conversion_info_in_comments.setVisible(self.force_entire_book)
        self.store_conversion_info_in_comments_help_row.setVisible(
            self.force_entire_book)

        self.create_zh_script_column_title = QLabel()
        advanced_group_box_layout.addWidget(self.create_zh_script_column_title)
        self.create_zh_script_column_purpose = QLabel()
        self.create_zh_script_column_purpose.setWordWrap(True)
        self.create_zh_script_column_purpose.setSizePolicy(
            QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.create_zh_script_column_purpose)
        self.create_zh_script_column_purpose_row = help_text_row(
            self, self.create_zh_script_column_purpose)
        self.create_zh_script_column_purpose_row.setSizePolicy(
            QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(
            self.create_zh_script_column_purpose_row)
        self.create_zh_script_column_help = QLabel()
        self.create_zh_script_column_help.setWordWrap(True)
        self.create_zh_script_column_help.setSizePolicy(
            QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.create_zh_script_column_help)
        self.create_zh_script_column_help_row = help_text_row(
            self, self.create_zh_script_column_help)
        self.create_zh_script_column_help_row.setSizePolicy(
            QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(
            self.create_zh_script_column_help_row)
        self.create_zh_script_column_btn = QPushButton()
        self.create_zh_script_column_btn.setText(_('Create Chinese script column'))
        self.create_zh_script_column_btn.clicked.connect(
            self._create_zh_script_column_clicked)
        advanced_group_box_layout.addWidget(self.create_zh_script_column_btn)
        self.create_zh_script_column_title.setVisible(self.force_entire_book)
        self.create_zh_script_column_purpose_row.setVisible(self.force_entire_book)
        self.create_zh_script_column_help_row.setVisible(self.force_entire_book)
        self.create_zh_script_column_btn.setVisible(self.force_entire_book)

        # --- Bilingual annotation ---
        self.bilingual_heading = QLabel(_('Bilingual annotation section'))
        style_subheading_label(self.bilingual_heading, section_break=True)
        self.bilingual_heading.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.bilingual_heading)

        self.bilingual_example_row, self.bilingual_example_card = build_example_preview_card(
            self, title=_('Example'), interactive=True)
        self.bilingual_example_row.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.bilingual_example_row)
        self.bilingual_example_card.clicked.connect(self._on_bilingual_example_clicked)

        self.bilingual_annotation = QCheckBox(_('Bilingual annotation'))
        advanced_group_box_layout.addWidget(self.bilingual_annotation)
        self.bilingual_annotation_help = QLabel()
        self.bilingual_annotation_help.setWordWrap(True)
        self.bilingual_annotation_help.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.bilingual_annotation_help)
        self.bilingual_annotation_help_row = help_text_row(self, self.bilingual_annotation_help)
        self.bilingual_annotation_help_row.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.bilingual_annotation_help_row)
        self.bilingual_annotation.toggled.connect(
            self._on_bilingual_annotation_toggled)

        self.bilingual_mode_label = QLabel(_('Bilingual original mode'))
        self.bilingual_mode_label_row = help_text_row(self, self.bilingual_mode_label)
        self.bilingual_mode_label_row.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.bilingual_mode_label_row)

        bilingual_mode_group = QButtonGroup(self)
        self.bilingual_mode_full_button = QRadioButton(
            _('Bilingual mode keep full original'))
        bilingual_mode_group.addButton(self.bilingual_mode_full_button)
        self.bilingual_mode_changed_button = QRadioButton(
            _('Bilingual mode keep changed characters'))
        bilingual_mode_group.addButton(self.bilingual_mode_changed_button)
        self.bilingual_mode_full_button.setChecked(True)
        self.bilingual_mode_buttons_row = QWidget(self)
        bilingual_mode_buttons_layout = QVBoxLayout(self.bilingual_mode_buttons_row)
        configure_layout(bilingual_mode_buttons_layout, 'radio')
        bilingual_mode_buttons_layout.setContentsMargins(HELP_TEXT_INDENT, 0, 0, 0)
        bilingual_mode_buttons_layout.addWidget(self.bilingual_mode_full_button)
        bilingual_mode_buttons_layout.addWidget(self.bilingual_mode_changed_button)
        advanced_group_box_layout.addWidget(self.bilingual_mode_buttons_row)
        self.bilingual_mode_full_button.toggled.connect(self._on_bilingual_mode_changed)
        self.bilingual_mode_changed_button.toggled.connect(self._on_bilingual_mode_changed)

        self.force_pivot_conversion = QCheckBox(_(
            'Forced conversion (coverage first)'))
        advanced_group_box_layout.addWidget(self.force_pivot_conversion)
        self.force_pivot_conversion_help = QLabel()
        self.force_pivot_conversion_help.setWordWrap(True)
        self.force_pivot_conversion_help.setSizePolicy(
            QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.force_pivot_conversion_help)
        self.force_pivot_conversion_help_row = help_text_row(
            self, self.force_pivot_conversion_help)
        self.force_pivot_conversion_help_row.setSizePolicy(
            QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(
            self.force_pivot_conversion_help_row)

        # --- Image text ---
        self.image_text_heading = QLabel(_('Image text'))
        style_subheading_label(self.image_text_heading, section_break=True)
        self.image_text_heading.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.image_text_heading)

        self._vision_ocr_unsupported_notice_pending = False
        self.enable_vision_ocr_enhancement = QCheckBox(_('Enable Vision OCR image enhancement'))
        self.enable_vision_ocr_enhancement.toggled.connect(self._on_vision_ocr_toggled)
        advanced_group_box_layout.addWidget(self.enable_vision_ocr_enhancement)
        self.vision_ocr_help = QLabel()
        self.vision_ocr_help.setWordWrap(True)
        self.vision_ocr_help.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.vision_ocr_help)
        self.vision_ocr_help_row = help_text_row(self, self.vision_ocr_help)
        self.vision_ocr_help_row.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.vision_ocr_help_row)

        # --- Lighter output ---
        self.lighter_output_heading = QLabel(_('Lighter output'))
        style_subheading_label(self.lighter_output_heading, section_break=True)
        self.lighter_output_heading.setSizePolicy(
            QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.lighter_output_heading)

        self.remove_embedded_fonts = QCheckBox(_('Remove embedded font files'))
        advanced_group_box_layout.addWidget(self.remove_embedded_fonts)
        self.remove_embedded_fonts_help = QLabel()
        self.remove_embedded_fonts_help.setWordWrap(True)
        self.remove_embedded_fonts_help.setSizePolicy(
            QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.remove_embedded_fonts_help)
        self.remove_embedded_fonts_help_row = help_text_row(
            self, self.remove_embedded_fonts_help)
        self.remove_embedded_fonts_help_row.setSizePolicy(
            QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.remove_embedded_fonts_help_row)

        self.remove_image_files = QCheckBox(_('Remove image files from book'))
        advanced_group_box_layout.addWidget(self.remove_image_files)
        self.remove_image_files_help = QLabel()
        self.remove_image_files_help.setWordWrap(True)
        self.remove_image_files_help.setSizePolicy(
            QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.remove_image_files_help)
        self.remove_image_files_help_row = help_text_row(
            self, self.remove_image_files_help)
        self.remove_image_files_help_row.setSizePolicy(
            QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.remove_image_files_help_row)
        self.remove_image_files.toggled.connect(self._on_remove_image_files_toggled)

        self.remove_leading_spaces = QCheckBox(_('Remove leading spaces'))
        advanced_group_box_layout.addWidget(self.remove_leading_spaces)
        self.remove_leading_spaces_help = QLabel()
        self.remove_leading_spaces_help.setWordWrap(True)
        self.remove_leading_spaces_help.setSizePolicy(
            QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.remove_leading_spaces_help)
        self.remove_leading_spaces_help_row = help_text_row(
            self, self.remove_leading_spaces_help)
        self.remove_leading_spaces_help_row.setSizePolicy(
            QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.remove_leading_spaces_help_row)

        self.add_paragraph_gap = QCheckBox(_('Add paragraph gap'))
        advanced_group_box_layout.addWidget(self.add_paragraph_gap)
        self.add_paragraph_gap_help = QLabel()
        self.add_paragraph_gap_help.setWordWrap(True)
        self.add_paragraph_gap_help.setSizePolicy(
            QSizePolicy.Expanding, QSizePolicy.Maximum)
        style_help_label(self.add_paragraph_gap_help)
        self.add_paragraph_gap_help_row = help_text_row(
            self, self.add_paragraph_gap_help)
        self.add_paragraph_gap_help_row.setSizePolicy(
            QSizePolicy.Preferred, QSizePolicy.Maximum)
        advanced_group_box_layout.addWidget(self.add_paragraph_gap_help_row)

        self._update_advanced_help_and_examples()

        self.book_source_button.toggled.connect(self.on_button_toggled)

        layout.addWidget(make_section_divider(self))
        footer_layout = QHBoxLayout()
        configure_layout(footer_layout, 'footer')
        self.about_btn = QPushButton()
        self.about_btn.clicked.connect(self._show_about_dialog)
        self.about_unread_dot = QLabel(self.about_btn)
        self.about_unread_dot.setFixedSize(8, 8)
        try:
            transparent = Qt.WidgetAttribute.WA_TransparentForMouseEvents
        except AttributeError:
            transparent = Qt.WA_TransparentForMouseEvents
        self.about_unread_dot.setAttribute(transparent, True)
        self.about_unread_dot.raise_()
        self.about_btn.installEventFilter(self)
        footer_layout.addWidget(self.about_btn)
        self.check_updates_btn = QPushButton()
        self.check_updates_btn.clicked.connect(self._open_release_thread)
        footer_layout.addWidget(self.check_updates_btn)
        self.mode_switch_btn = QPushButton()
        self.mode_switch_btn.clicked.connect(self._toggle_config_mode)
        self._set_mode_switch_icon()
        footer_layout.addWidget(self.mode_switch_btn)
        footer_layout.addStretch(1)
        self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.button_box.accepted.connect(self._ok_clicked)
        self.button_box.rejected.connect(self._reject_clicked)
        footer_layout.addWidget(self.button_box)
        layout.addLayout(footer_layout)

        self.set_to_preferences()
        self.apply_translations()
        self.update_gui()
        ui_lang = normalize_ui_language(self.ui_lang_combo.currentIndex())
        if not self.prefs.get('has_user_preferences', False):
            self._apply_conversion_direction_for_ui_language(ui_lang)
            self._apply_script_detect_direction_if_first_run()
            self._apply_locale_defaults_for_selected_direction(ui_lang)
            self._apply_output_orientation_default_for_ui_language(ui_lang, force=True)
            self._apply_symbol_profile_default(force=True)
        else:
            self._apply_symbol_profile_default()
        self.about_btn.setText(_('About'))
        self.check_updates_btn.setText(_("What's new"))
        if self.start_minimal:
            self._enter_minimal_mode()
        else:
            self._apply_mode_visibility()
        if not self.start_minimal and not self.prefs.get('about_shown', True):
            self._show_about_dialog(first_run=True)
        apply_dialog_stylesheet(self)

    def _show_about_dialog(self, first_run=False):
        dlg = PluginAboutDialog(self, self.prefs, first_run=first_run)
        dlg.exec_()
        dlg.mark_first_run_complete()
        self.refresh_about_unread_dot()
        if first_run:
            # Sync main dialog after first-run UI language selection.
            lang = normalize_ui_language(
                self.prefs.get('ui_language', detect_calibre_ui_language()))
            apply_ui_language_from_prefs(self.prefs)
            self.ui_lang_combo.blockSignals(True)
            self.ui_lang_combo.setCurrentIndex(lang)
            self.ui_lang_combo.blockSignals(False)
            self.on_ui_language_changed(lang)

    def _open_release_thread(self):
        confirm_and_open_release_notes(self)

    def _update_target_phrases_help_text(self):
        help_text = _('Use target region phrases help')
        self.use_target_phrases_help.setText(help_text)
        self.use_target_phrases.setToolTip('')

    def _update_jieba_segmentation_help_text(self):
        help_text = _('Use Jieba segmentation help')
        self.use_jieba_segmentation_help.setText(help_text)
        self.use_jieba_segmentation.setToolTip('')

    def _update_opencc_dict_version_label(self):
        self.opencc_dict_version_label.setText(format_opencc_dict_version_label())

    def _update_mediawiki_zhconv_help_text(self):
        help_text = _('MediaWiki post-processing help')
        self.use_mediawiki_zhconv_help.setText(help_text)
        self.use_mediawiki_zhconv.setToolTip('')

    def _populate_cjk_font_policy_combo(self):
        combo = self.cjk_font_policy_combo
        current = normalize_cjk_font_policy(
            combo.currentData() if combo.count() else None)
        combo.blockSignals(True)
        combo.clear()
        combo.addItem(_('CJK font policy keep'), CJK_FONT_POLICY_KEEP)
        combo.addItem(_('CJK font policy serif'), CJK_FONT_POLICY_SERIF)
        combo.addItem(_('CJK font policy sans'), CJK_FONT_POLICY_SANS)
        idx = combo.findData(current)
        combo.setCurrentIndex(max(0, idx))
        combo.blockSignals(False)

    def _refresh_book_font_scan(self):
        path = self.book_font_scan_path
        if path:
            self._book_font_scan_info = scan_book_fonts_from_path(path)
        else:
            self._book_font_scan_info = None

    def _refresh_script_detect(self):
        path = self.book_font_scan_path
        if path:
            self._script_detect_kind, self._writing_mode_kind = inspect_book(path)
        else:
            self._script_detect_kind = None
            self._writing_mode_kind = None

    def _update_script_detect_hint_text(self):
        kind = getattr(self, '_script_detect_kind', None)
        if kind == SCRIPT_SIMPLIFIED:
            text = _('Script detect simplified')
            visible = True
        elif kind == SCRIPT_TRADITIONAL:
            text = _('Script detect traditional')
            visible = True
        else:
            text = ''
            visible = False
        self.script_detect_help.setText(text)
        self.script_detect_help.setVisible(visible)
        self.script_detect_help_row.setVisible(visible)

    def _update_writing_mode_hint_text(self):
        kind = getattr(self, '_writing_mode_kind', None)
        if kind == WRITING_VERTICAL:
            text = _('Writing mode detect vertical')
            visible = True
        elif kind == WRITING_HORIZONTAL:
            text = _('Writing mode detect horizontal')
            visible = True
        else:
            text = ''
            visible = False
        self.writing_mode_help.setText(text)
        self.writing_mode_help.setVisible(visible)
        self.writing_mode_help_row.setVisible(visible)

    def _apply_script_detect_direction_if_first_run(self):
        if self.prefs.get('has_user_preferences', False):
            return
        kind = getattr(self, '_script_detect_kind', None)
        if kind == SCRIPT_SIMPLIFIED:
            direction_button = self.simp_to_trad_button
        elif kind == SCRIPT_TRADITIONAL:
            direction_button = self.trad_to_simp_button
        else:
            return
        self.block_signals(True)
        direction_button.setChecked(True)
        self.block_signals(False)
        self.update_gui()

    def _cjk_font_policy_value(self):
        data = self.cjk_font_policy_combo.currentData()
        return normalize_cjk_font_policy(data)

    def _update_cjk_font_policy_help_text(self):
        help_text = format_cjk_font_policy_help(
            self._book_font_scan_info, self._cjk_font_policy_value())
        self.cjk_font_policy_help.setText(help_text)
        self.cjk_font_policy_combo.setToolTip('')

    def _populate_suffix_timestamp_format_combo(self):
        combo = self.suffix_timestamp_format_combo
        current = normalize_suffix_timestamp_format(
            combo.currentData() if combo.count() else SUFFIX_TIMESTAMP_DEFAULT)
        combo.blockSignals(True)
        combo.clear()
        combo.addItem(_('Suffix timestamp off'), SUFFIX_TIMESTAMP_OFF)
        combo.addItem(_('Suffix timestamp iso'), SUFFIX_TIMESTAMP_ISO)
        combo.addItem(_('Suffix timestamp compact'), SUFFIX_TIMESTAMP_COMPACT)
        combo.addItem(
            _('Suffix timestamp no seconds'), SUFFIX_TIMESTAMP_NO_SECONDS)
        idx = combo.findData(current)
        combo.setCurrentIndex(max(0, idx))
        combo.blockSignals(False)

    def _suffix_timestamp_format_value(self):
        return normalize_suffix_timestamp_format(
            self.suffix_timestamp_format_combo.currentData())

    def _bilingual_mode_value(self):
        if self.bilingual_mode_changed_button.isChecked():
            return BILINGUAL_MODE_CHANGED
        return BILINGUAL_MODE_FULL

    def _set_bilingual_mode_value(self, mode):
        mode = normalize_bilingual_mode(mode)
        self.bilingual_mode_full_button.blockSignals(True)
        self.bilingual_mode_changed_button.blockSignals(True)
        if mode == BILINGUAL_MODE_CHANGED:
            self.bilingual_mode_changed_button.setChecked(True)
        else:
            self.bilingual_mode_full_button.setChecked(True)
        self.bilingual_mode_full_button.blockSignals(False)
        self.bilingual_mode_changed_button.blockSignals(False)

    def _sample_current_text_for_symbol_example(self, limit=8000):
        '''Best-effort sample of the current editor file / selection text.'''
        if self.force_entire_book:
            return None
        try:
            from calibre.gui2.tweak_book import current_container, editor_name
            from calibre.ebooks.oeb.polish.container import OEB_DOCS
        except Exception:
            return None
        try:
            container = current_container()
            if container is None:
                return None
            current_editor = getattr(
                getattr(self.parent, 'central', None), 'current_editor', None)
            name = editor_name(current_editor) if current_editor is not None else None
            if not name or container.mime_map.get(name) not in OEB_DOCS:
                return None
            data = container.raw_data(name)
            if isinstance(data, bytes):
                data = data.decode('utf-8', 'replace')
            elif not isinstance(data, str):
                data = str(data or '')
            # Prefix only — enough to judge quote style / 简繁 without
            # rescanning huge chapters on every UI refresh.
            if len(data) > limit * 6:
                data = data[:limit * 6]
            text = re.sub(r'(?is)<(script|style)\b[^>]*>.*?</\1>', '', data)
            text = re.sub(r'<[^>]+>', '', text)
            text = re.sub(r'\s+', '', text)
            if not text:
                return None
            return text[:limit]
        except Exception:
            return None

    def _detect_traditional_from_text(self, text):
        '''Return True/False/None from quote usage, then 简繁 distinctive chars.'''
        if not text:
            return None
        trad_quotes = (
            text.count('「') + text.count('」')
            + text.count('『') + text.count('』'))
        simp_quotes = (
            text.count('\u201c') + text.count('\u201d')
            + text.count('\u2018') + text.count('\u2019'))
        if trad_quotes != simp_quotes:
            return trad_quotes > simp_quotes

        # Reuse OpenCC STCharacters logic (same idea as mixed-input diagnostics):
        # traditional-only forms that are not simplified keys.
        trad_only, simp_only = _script_marker_char_sets()
        if not trad_only and not simp_only:
            return None
        trad_hits = sum(1 for ch in text if ch in trad_only)
        simp_hits = sum(1 for ch in text if ch in simp_only)
        if trad_hits == simp_hits:
            return None
        return trad_hits > simp_hits

    def _current_source_is_traditional(self):
        '''Whether the current/source text is Traditional Chinese.

        Prefer sampling the open file; otherwise use conversion direction /
        input locale (the dialog's existing model of source script).
        '''
        sample = self._sample_current_text_for_symbol_example()
        detected = self._detect_traditional_from_text(sample)
        if detected is not None:
            return detected

        conversion_type = self._selected_conversion_type()
        # 1=trad→simp, 3=trad→trad → source is traditional
        if conversion_type in (1, 3):
            return True
        # 2=simp→trad → source is simplified
        if conversion_type == 2:
            return False
        # No character conversion: input locale 1/2 = HK/TW traditional.
        return self.input_combo.currentIndex() in (1, 2)

    def _quotation_no_change_example(self):
        '''No-change preview: 「萬里長城」 or “万里长城” for current source script.'''
        if self._current_source_is_traditional():
            return '「{}」'.format(_('Quote example text trad'))
        return '\u201c{}\u201d'.format(_('Quote example text simp'))

    def _update_quotation_example(self, flash=False):
        self.quotation_example_card.set_title(_('Example'))
        self.quotation_example_card.setToolTip(_('Click example to switch option'))
        if self.quotation_simp_to_trad_button.isChecked():
            text = _('Quote example to trad')
        elif self.quotation_trad_to_simp_button.isChecked():
            text = _('Quote example to simp')
        else:
            text = self._quotation_no_change_example()
        self.quotation_example_card.set_plain_example(text, flash=flash)

    def _update_suffix_example(self, flash=False):
        self.suffix_example_card.set_title(_('Example'))
        self.suffix_example_card.setToolTip(_('Click example to switch option'))
        fmt = self._suffix_timestamp_format_value()
        if fmt == SUFFIX_TIMESTAMP_OFF:
            example = _('Generated book suffix example off')
        else:
            target = title_suffix_target_label(
                self._selected_conversion_type(),
                max(0, self.output_combo.currentIndex()),
            )
            if fmt == SUFFIX_TIMESTAMP_COMPACT:
                template = _('Generated book suffix example compact')
            elif fmt == SUFFIX_TIMESTAMP_NO_SECONDS:
                template = _('Generated book suffix example no seconds')
            else:
                template = _('Generated book suffix example iso')
            example = template.format(target)
        self.suffix_example_card.set_code_example(example, flash=flash)
        # Keep clickable so users can cycle formats even when Off is selected.
        self.suffix_example_card.setEnabled(True)

    def _update_bilingual_example(self, flash=False):
        self.bilingual_example_card.set_title(_('Example'))
        self.bilingual_example_card.setToolTip(_('Click example to switch option'))
        primary = _('Bilingual example primary')
        if self._bilingual_mode_value() == BILINGUAL_MODE_CHANGED:
            secondary = _('Bilingual example changed secondary')
        else:
            secondary = _('Bilingual example full secondary')
        self.bilingual_example_card.set_bilingual_example(
            primary, secondary, flash=flash)

    def _update_conversion_info_comments_preview(self, _checked=False):
        '''Show the Comments conversion-info template under the checkbox.'''
        text = preview_conversion_info_comment_text(
            self._selected_conversion_type(),
            max(0, self.input_combo.currentIndex()),
            max(0, self.output_combo.currentIndex()),
            use_target_phrases=self.use_target_phrases.isChecked(),
        )
        self.store_conversion_info_in_comments_help.setText(text)
        self.store_conversion_info_in_comments.setToolTip('')
        # Keep preview visible when unchecked; dim muted style when off.
        style_help_label(
            self.store_conversion_info_in_comments_help,
            enabled=self.store_conversion_info_in_comments.isChecked())

    def _library_selected_book_ids(self):
        gui = self.parent
        view = getattr(gui, 'library_view', None)
        if view is None:
            return []
        try:
            rows = view.selectionModel().selectedRows()
        except Exception:
            return []
        if not rows:
            return []
        model = view.model()
        book_ids = []
        for row in rows:
            try:
                book_ids.append(model.id(row.row()))
            except Exception:
                continue
        return book_ids

    def _book_title(self, db, book_id):
        try:
            title = db.title(book_id, index_is_id=True)
        except Exception:
            title = None
        title = (title or '').strip()
        return title or str(book_id)

    def _book_format_path(self, db, book_id):
        try:
            fmts = (db.formats(book_id, index_is_id=True) or '')
        except Exception:
            return None
        present = [item.strip().upper() for item in fmts.split(',') if item.strip()]
        for fmt in ('EPUB', 'AZW3'):
            if fmt in present:
                try:
                    return db.format_abspath(book_id, fmt, index_is_id=True)
                except Exception:
                    return None
        return None

    def _script_mark_for_book(self, db, book_id, path):
        '''Chinese mark for this book, or '' when the script is not clear.'''
        from calibre_plugins.chinese_text_conversion.library_flow import (
            languages_from_metadata)
        from calibre_plugins.chinese_text_conversion.resources.script_detect import (
            identify_book)
        kind = identify_book(path)
        if kind == SCRIPT_SIMPLIFIED:
            return '简体中文'
        if kind != SCRIPT_TRADITIONAL:
            return ''
        langs = []
        try:
            mi = db.get_metadata(book_id, index_is_id=True)
            langs = languages_from_metadata(mi)
        except Exception:
            langs = []
        blob = ' '.join(
            str(lang).replace('-', '_').lower() for lang in langs)
        if 'hk' in blob.split('_') or blob.endswith('_hk') or '_hk' in blob:
            return '繁體中文_香港'
        if '_tw' in blob or blob.endswith('_tw'):
            return '繁體中文_台灣'
        return '繁体中文'

    def _create_zh_script_column_clicked(self):
        from calibre_plugins.chinese_text_conversion.custom_columns import (
            create_zh_script_column, read_zh_script_tokens,
            write_zh_script_tokens, zh_script_column_exists)
        title = _('Create Chinese script column')
        db = getattr(self.parent, 'current_db', None)
        if db is None:
            show_problem(
                self, title, _('Chinese script column no library'), show=True)
            return
        book_ids = self._library_selected_book_ids()
        if not book_ids:
            show_problem(
                self, title, _('Chinese script mark no selection'), show=True)
            return
        if len(book_ids) != 1:
            titles = '、'.join(
                self._book_title(db, book_id) for book_id in book_ids[:8])
            show_problem(
                self, title,
                _('Chinese script mark not one book').format(
                    count=len(book_ids), titles=titles),
                show=True)
            return
        book_id = book_ids[0]
        book_title = self._book_title(db, book_id)
        existing = read_zh_script_tokens(db, book_id)
        if existing:
            show_notice(
                self, title,
                _('Chinese script mark already').format(
                    title=book_title, marks='，'.join(existing)),
                show=True)
            return
        path = self._book_format_path(db, book_id)
        if not path:
            show_problem(
                self, title,
                _('Chinese script mark no format').format(title=book_title),
                show=True)
            return
        mark = self._script_mark_for_book(db, book_id, path)
        if not mark:
            show_problem(
                self, title,
                _('Chinese script mark unknown script').format(title=book_title),
                show=True)
            return
        column_was_new = not zh_script_column_exists(db)
        try:
            create_zh_script_column(db)
            wrote = write_zh_script_tokens(db, book_id, [mark])
        except Exception as err:
            show_problem(
                self, title,
                _('Chinese script mark failed').format(
                    title=book_title, marks=mark, error=err),
                show=True)
            return
        if not wrote:
            show_problem(
                self, title,
                _('Chinese script mark failed').format(
                    title=book_title, marks=mark,
                    error=_('Chinese script mark not saved')),
                show=True)
            return
        try:
            self.parent.library_view.model().refresh_ids([book_id])
        except Exception:
            pass
        message_key = (
            'Chinese script mark added restart'
            if column_was_new else 'Chinese script mark added')
        show_notice(
            self, title,
            _(message_key).format(title=book_title, marks=mark),
            show=True)

    def _update_script_column_availability(self):
        show = self.force_entire_book
        self.create_zh_script_column_title.setText(_('Chinese script column title'))
        self.create_zh_script_column_purpose.setText(_(
            'Chinese script column purpose'))
        self.create_zh_script_column_btn.setText(_('Create Chinese script column'))
        self.create_zh_script_column_btn.setToolTip('')
        self.create_zh_script_column_title.setVisible(show)
        self.create_zh_script_column_purpose_row.setVisible(show)
        self.create_zh_script_column_help_row.setVisible(False)
        self.create_zh_script_column_btn.setVisible(show)

    def _update_advanced_help_and_examples(self):
        self.quotation_marks_help.setText(_('Quotation marks help'))
        self.include_metadata_help.setText(_('Include metadata help'))
        self.include_metadata.setToolTip('')
        self._update_cjk_font_policy_help_text()
        self.append_conversion_suffix_help.setText(_('Generated book suffix help'))
        self.suffix_timestamp_format_combo.setToolTip('')
        self.use_conversion_date_help.setText(_(
            'Use conversion date for new book help'))
        self.use_conversion_date.setToolTip('')
        self._update_conversion_info_comments_preview()
        self._update_script_column_availability()
        self.bilingual_annotation_help.setText(_('Bilingual annotation help'))
        self.bilingual_annotation.setToolTip('')
        self.bilingual_mode_label.setText(_('Bilingual original mode'))
        self.force_pivot_conversion_help.setText(_('Forced conversion coverage help'))
        self.force_pivot_conversion.setToolTip('')
        self._update_vision_ocr_help_text()
        self.remove_embedded_fonts_help.setText(_('Remove embedded font files help'))
        self.remove_embedded_fonts.setToolTip('')
        self.remove_image_files_help.setText(_('Remove image files from book help'))
        self.remove_image_files.setToolTip('')
        self.remove_leading_spaces_help.setText(_('Remove leading spaces help'))
        self.remove_leading_spaces.setToolTip('')
        self.add_paragraph_gap_help.setText(_('Add paragraph gap help'))
        self.add_paragraph_gap.setToolTip('')
        self._update_quotation_example()
        self._update_suffix_example()
        self._update_bilingual_example()

    def _on_quotation_option_changed(self, _checked=False):
        if not _checked:
            return
        self._update_quotation_example(flash=True)
        self.update_gui()

    def _on_quotation_example_clicked(self):
        if self.quotation_no_change_button.isChecked():
            next_button = self.quotation_simp_to_trad_button
        elif self.quotation_simp_to_trad_button.isChecked():
            next_button = self.quotation_trad_to_simp_button
        else:
            next_button = self.quotation_no_change_button
        next_button.setChecked(True)
        self._mark_symbol_profile_user_set()

    def _on_suffix_example_clicked(self):
        if not self.suffix_example_row.isVisible():
            return
        combo = self.suffix_timestamp_format_combo
        if combo.count() <= 0:
            return
        combo.setCurrentIndex((combo.currentIndex() + 1) % combo.count())

    def _on_suffix_timestamp_format_changed(self, _index=0):
        self._update_suffix_example(flash=True)

    def _on_bilingual_mode_changed(self, _checked=False):
        if not _checked:
            return
        self._update_bilingual_example(flash=True)

    def _on_bilingual_example_clicked(self):
        if self.no_conversion_button.isChecked():
            return
        if not self.bilingual_annotation.isChecked():
            self.bilingual_annotation.setChecked(True)
            return
        if self.bilingual_mode_full_button.isChecked():
            self.bilingual_mode_changed_button.setChecked(True)
        else:
            self.bilingual_mode_full_button.setChecked(True)

    def _on_bilingual_annotation_toggled(self, checked):
        if not checked:
            self.force_pivot_conversion.blockSignals(True)
            self.force_pivot_conversion.setChecked(False)
            self.force_pivot_conversion.blockSignals(False)
        self._update_bilingual_example(flash=True)
        self.update_gui()

    def _update_trad_to_trad_help_text(self):
        self.trad_to_trad_help.setText(_('Traditional to Traditional help'))

    def _apply_conversion_direction_for_ui_language(self, lang_index):
        '''简体界面 → 繁体到简体；繁体界面 → 简体到繁体（与常见转换习惯一致）。'''
        if lang_index == UI_LANG_ZH_CN:
            direction_button = self.trad_to_simp_button
        elif lang_index in TRADITIONAL_UI_LANGS:
            direction_button = self.simp_to_trad_button
        else:
            return
        self.block_signals(True)
        direction_button.setChecked(True)
        self.block_signals(False)
        self.update_gui()

    def _ui_output_locale(self, lang_index):
        if lang_index == UI_LANG_ZH_CN:
            return 0  # Mainland
        if lang_index == UI_LANG_ZH_TW:
            return 2  # Taiwan
        if lang_index == UI_LANG_ZH_HK:
            return 1  # Hong Kong
        return None

    def _preferred_traditional_locale(self, lang_index):
        # Traditional UI keeps output aligned with UI locale;
        # Simplified UI defaults to Taiwan for traditional output/input.
        if lang_index == UI_LANG_ZH_HK:
            return 1
        if lang_index in TRADITIONAL_UI_LANGS:
            return 2
        return 2

    def _alternate_traditional_locale(self, locale_idx):
        # Keep traditional locale choices mutually exclusive between HK and TW.
        if locale_idx == 1:
            return 2
        if locale_idx == 2:
            return 1
        return 2

    def _apply_locale_defaults_for_selected_direction(self, lang_index):
        changed = False
        pref_trad = self._preferred_traditional_locale(lang_index)
        alt_trad = self._alternate_traditional_locale(pref_trad)
        input_idx = self.input_combo.currentIndex()
        output_idx = self.output_combo.currentIndex()

        if self.trad_to_simp_button.isChecked():
            target_input, target_output = pref_trad, 0
        elif self.simp_to_trad_button.isChecked():
            target_input, target_output = 0, pref_trad
        elif self.trad_to_trad_button.isChecked():
            # trad->trad always keeps both sides traditional and mutually exclusive.
            target_input, target_output = pref_trad, alt_trad
        else:
            target_input, target_output = -1, -1

        self.block_signals(True)
        if input_idx != target_input:
            self.input_combo.setCurrentIndex(target_input)
            changed = True
        if output_idx != target_output:
            self.output_combo.setCurrentIndex(target_output)
            changed = True
        self.block_signals(False)
        if changed:
            self.update_gui()

    def _apply_output_orientation_default_for_ui_language(self, lang_index, force=False):
        '''仅在用户未手动改动时按界面语言给出文字方向默认建议。'''
        if self.output_orientation_user_set and not force:
            return
        # Localized defaults:
        # - zh_TW: prefer vertical
        # - zh_HK: prefer horizontal
        # - zh_CN: prefer horizontal
        # - en: keep current selection (no auto switch)
        if lang_index == UI_LANG_ZH_TW:
            target_idx = 2  # Vertical
        elif lang_index == UI_LANG_ZH_HK:
            target_idx = 1  # Horizontal
        elif lang_index == UI_LANG_ZH_CN:
            target_idx = 1  # Horizontal
        else:
            return
        self.block_signals(True)
        self._set_output_orientation_index(target_idx)
        self.block_signals(False)
        self.direction_changed()
        self.update_gui()

    def _output_orientation_index(self):
        if self.text_dir_horizontal_button.isChecked():
            return 1
        if self.text_dir_vertical_button.isChecked():
            return 2
        return 0

    def _set_output_orientation_index(self, index):
        buttons = (
            self.text_dir_no_change_button,
            self.text_dir_horizontal_button,
            self.text_dir_vertical_button,
        )
        if 0 <= index < len(buttons):
            buttons[index].setChecked(True)

    def _set_text_direction_enabled(self, enabled):
        for btn in (
            self.text_dir_no_change_button,
            self.text_dir_horizontal_button,
            self.text_dir_vertical_button,
        ):
            btn.setEnabled(enabled)

    def _on_text_direction_clicked(self, _button):
        self._mark_output_orientation_user_set()
        self.direction_changed()
        self._apply_symbol_profile_default()

    def _is_hk_tw_cross_conversion(self):
        if not self.trad_to_trad_button.isChecked():
            return False
        input_locale = self.input_combo.currentIndex()
        output_locale = self.output_combo.currentIndex()
        return (input_locale == 1 and output_locale == 2) or (input_locale == 2 and output_locale == 1)

    def _on_locale_changed(self, _index):
        self.update_gui()
        self._apply_symbol_profile_default()

    def _selected_conversion_type(self):
        if self.trad_to_simp_button.isChecked():
            return 1
        if self.simp_to_trad_button.isChecked():
            return 2
        if self.trad_to_trad_button.isChecked():
            return 3
        return 0

    def _suggest_symbol_profile(self):
        orientation = self._output_orientation_index()
        input_locale = self.input_combo.currentIndex()
        output_locale = self.output_combo.currentIndex()
        conversion_type = self._selected_conversion_type()

        # 引号随简繁转换方向关联（按目标文种），不依赖文字方向。
        # 繁→简 → 「」『』改为 “”‘’；简→繁 → “”‘’改为 「」『』。
        if conversion_type == 1:
            quotation_type = 1
        elif conversion_type == 2:
            quotation_type = 2
        else:
            quotation_type = 0

        # 横竖标点仍依赖文字方向；仅在方向明确时建议开启。
        update_punctuation = False
        if orientation == 1 and output_locale == 0 and (
                conversion_type == 1 or input_locale in (1, 2)):
            update_punctuation = True
            if quotation_type == 0:
                quotation_type = 1
        elif orientation == 2 and output_locale in (1, 2) and (
                conversion_type == 2 or input_locale == 0):
            update_punctuation = True
            if quotation_type == 0:
                quotation_type = 2

        return quotation_type, update_punctuation

    def _apply_symbol_profile_default(self, force=False):
        if self.symbol_profile_user_set and not force:
            return

        quotation_type, update_punctuation = self._suggest_symbol_profile()
        self.block_signals(True)
        if quotation_type == 1:
            self.quotation_trad_to_simp_button.setChecked(True)
        elif quotation_type == 2:
            self.quotation_simp_to_trad_button.setChecked(True)
        else:
            self.quotation_no_change_button.setChecked(True)
        self.update_punctuation.setChecked(update_punctuation)
        self.block_signals(False)
        self.update_gui()

    def _apply_quotation_for_ui_language(self, lang_index):
        '''简体界面 → 「」→“”；繁体界面 → “”→「」（常见转换习惯）。'''
        if lang_index not in (UI_LANG_ZH_CN,) and lang_index not in TRADITIONAL_UI_LANGS:
            return
        for btn in (
            self.quotation_no_change_button,
            self.quotation_trad_to_simp_button,
            self.quotation_simp_to_trad_button,
        ):
            btn.blockSignals(True)
        if lang_index == UI_LANG_ZH_CN:
            self.quotation_trad_to_simp_button.setChecked(True)
        else:
            self.quotation_simp_to_trad_button.setChecked(True)
        for btn in (
            self.quotation_no_change_button,
            self.quotation_trad_to_simp_button,
            self.quotation_simp_to_trad_button,
        ):
            btn.blockSignals(False)

    def on_ui_language_changed(self, index):
        from calibre_plugins.chinese_text_conversion.i18n import set_ui_language
        lang_index = normalize_ui_language(index)
        saved_pref_lang = normalize_ui_language(
            self.prefs.get('profile_ui_language',
                           self.prefs.get('ui_language', detect_calibre_ui_language())))
        # Persist UI language selection immediately so reopening the dialog
        # always uses the most recently chosen language.
        self.prefs['ui_language'] = lang_index
        self.prefs.commit()
        set_ui_language(lang_index)
        self.apply_translations()
        has_user_preferences = bool(self.prefs.get('has_user_preferences', False))
        if has_user_preferences and (lang_index == saved_pref_lang):
            # Restore last successful run settings when user returns to
            # the language tied to their saved preference profile.
            self.set_to_preferences()
        else:
            self._apply_conversion_direction_for_ui_language(lang_index)
            if not has_user_preferences:
                self._apply_script_detect_direction_if_first_run()
            self._apply_locale_defaults_for_selected_direction(lang_index)
            self._apply_output_orientation_default_for_ui_language(lang_index, force=True)
            self._apply_symbol_profile_default(force=True)
        self._apply_symbol_profile_default()
        self.update_gui()

    def _mark_input_locale_user_set(self, *_args):
        self.input_locale_user_set = True

    def _mark_output_locale_user_set(self, *_args):
        self.output_locale_user_set = True

    def _mark_output_orientation_user_set(self, *_args):
        self.output_orientation_user_set = True

    def _mark_symbol_profile_user_set(self, *_args):
        self.symbol_profile_user_set = True

    def _on_use_target_phrases_changed(self, _state):
        # Persist immediately (same behavior as UI language):
        # dialog reopen always reflects the latest user choice.
        self.prefs['use_target_phrases'] = self.use_target_phrases.isChecked()
        self.prefs.commit()

    def _on_use_jieba_segmentation_changed(self, _state):
        self.prefs['use_jieba_segmentation'] = self.use_jieba_segmentation.isChecked()
        self.prefs.commit()

    def _on_use_mediawiki_zhconv_changed(self, _state):
        self.prefs['use_mediawiki_zhconv'] = self.use_mediawiki_zhconv.isChecked()
        self.prefs.commit()

    def apply_translations(self):
        self.setWindowTitle(_('Chinese Conversion'))
        self.ui_lang_label.setText(_('Interface Language:'))
        ui_lang_idx = self.ui_lang_combo.currentIndex()
        self.ui_lang_combo.blockSignals(True)
        self.ui_lang_combo.clear()
        self.ui_lang_combo.addItems(ui_language_combo_items())
        self.ui_lang_combo.setCurrentIndex(
            normalize_ui_language(ui_lang_idx))

        self._init_quote_strings()

        self.operation_group_box.setTitle(_('Conversion Direction'))
        self.no_conversion_button.setText(_('No Conversion'))
        self.trad_to_simp_button.setText(_('Traditional to Simplified'))
        self.simp_to_trad_button.setText(_('Simplified to Traditional'))
        self.trad_to_trad_button.setText(_('Traditional to Traditional'))
        self._update_script_detect_hint_text()
        self._update_trad_to_trad_help_text()

        self.style_group_box.setTitle(_('Language Styles'))
        self.input_region_label.setText(_('Input:'))
        self.output_region_label.setText(_('Output:'))
        for combo, regions in (
            (self.input_combo, [_('Mainland'), _('Hong Kong'), _('Taiwan'), _('Japanese Kanji')]),
             (self.output_combo, [_('Mainland'), _('Hong Kong'), _('Taiwan'), _('Japanese Kanji')]),
        ):
            idx = combo.currentIndex()
            combo.blockSignals(True)
            combo.clear()
            combo.addItems(regions)
            if idx >= 0:
                combo.setCurrentIndex(idx)
            combo.blockSignals(False)
        self.input_combo.setToolTip('')
        self.output_combo.setToolTip('')
        self.use_target_phrases.setText(_('Use output target phrases if possible'))
        self._update_target_phrases_help_text()
        self.use_jieba_segmentation.setText(_('Use Jieba segmentation (experimental)'))
        self._update_jieba_segmentation_help_text()
        self.use_mediawiki_zhconv.setText(_('MediaWiki post-processing'))
        self._update_mediawiki_zhconv_help_text()
        self._update_opencc_dict_version_label()

        self.text_direction_group_box.setTitle(_('Text Direction:'))
        self.text_direction_group_box.setToolTip('')
        self.text_dir_no_change_button.setText(_('No Change'))
        self.text_dir_horizontal_button.setText(_('Horizontal (short)'))
        self.text_dir_vertical_button.setText(_('Vertical (short)'))
        self.text_dir_no_change_button.setToolTip(_('Keep original layout'))
        self.text_dir_horizontal_button.setToolTip(_('Horizontal'))
        self.text_dir_vertical_button.setToolTip(_('Vertical'))
        apply_text_direction_icons(
            self.text_dir_no_change_button,
            self.text_dir_horizontal_button,
            self.text_dir_vertical_button,
        )
        self._update_writing_mode_hint_text()

        self.advanced_group_box.setTitle(_('Advanced options'))
        self.quotation_heading.setText(_('Quotation Marks'))
        self.quotation_no_change_button.setText(_('No Change'))
        self.quotation_trad_to_simp_button.setText(self.quote_for_simp_target)
        self.quotation_simp_to_trad_button.setText(self.quote_for_trad_target)
        self.update_punctuation.setText(_('Update punctuation'))
        self.punc_settings_btn.setText(_('Settings...'))
        self.output_fonts_heading.setText(_('Output and fonts'))
        self.include_metadata.setText(_('Include metadata'))
        self.cjk_font_policy_label.setText(_('CJK font policy'))
        self._populate_cjk_font_policy_combo()
        self.suffix_timestamp_format_label.setText(_('Suffix timestamp format'))
        self._populate_suffix_timestamp_format_combo()
        self.use_conversion_date.setText(_('Use conversion date for new book'))
        self.store_conversion_info_in_comments.setText(_(
            'Store conversion info in Comments'))
        self.bilingual_heading.setText(_('Bilingual annotation section'))
        self.bilingual_annotation.setText(_('Bilingual annotation'))
        self.bilingual_mode_full_button.setText(
            _('Bilingual mode keep full original'))
        self.bilingual_mode_changed_button.setText(
            _('Bilingual mode keep changed characters'))
        self.force_pivot_conversion.setText(_(
            'Forced conversion (coverage first)'))
        self.image_text_heading.setText(_('Image text'))
        self.enable_vision_ocr_enhancement.setText(_('Enable Vision OCR image enhancement'))
        self.lighter_output_heading.setText(_('Lighter output'))
        self.remove_embedded_fonts.setText(_('Remove embedded font files'))
        self.remove_image_files.setText(_('Remove image files from book'))
        self.remove_leading_spaces.setText(_('Remove leading spaces'))
        self.add_paragraph_gap.setText(_('Add paragraph gap'))
        self._update_advanced_help_and_examples()

        self.book_source_button.setText(_('Entire eBook'))
        self.file_source_button.setText(_('Current File'))
        self.seltext_source_button.setText(_('Tagged Text in Current File'))
        self.seltext_source_button.setToolTip(
            _('“Tagged Text” is bracketed by <!--PI_SELTEXT_START--> and <!--PI_SELTEXT_END-->'))
        self.source_group_box.setTitle(_('Source'))
        self.ui_lang_combo.blockSignals(False)
        self.about_btn.setText(_('About'))
        self.check_updates_btn.setText(_("What's new"))
        self.refresh_about_unread_dot()
        self._translate_standard_buttons(self.button_box)
        if getattr(self, 'mode_switch_btn', None) is not None:
            self.mode_switch_btn.setText(
                _('Max config') if self.minimal_mode else _('Minimal config'))
            self.setWindowTitle(
                _('Minimal conversion') if self.minimal_mode else _('Chinese Conversion'))
        if getattr(self, 'style_group_box', None) is not None:
            self._apply_mode_visibility()

        if self.punctuation_dialog is not None:
            self.punctuation_dialog.apply_translations()

    def _style_about_unread_dot(self):
        if not hasattr(self, 'about_unread_dot'):
            return
        text_color = self.about_btn.palette().color(
            self.about_btn.foregroundRole()).name()
        self.about_unread_dot.setStyleSheet(
            'background-color: {}; border-radius: 4px; border: none;'.format(
                text_color))

    def _position_about_unread_dot(self):
        if not hasattr(self, 'about_unread_dot') or not hasattr(self, 'about_btn'):
            return
        dot = self.about_unread_dot
        btn = self.about_btn
        dot.move(max(0, btn.width() - dot.width() - 2), 2)

    def refresh_about_unread_dot(self):
        if not hasattr(self, 'about_unread_dot'):
            return
        seen = (self.prefs.get('about_latest_update_seen_version') or '').strip()
        current = '{}|{}'.format(PLUGIN_VERSION, PLUGIN_ABOUT_LAST_UPDATED)
        ebbinghaus_unseen = not bool(
            self.prefs.get(EBBINGHAUS_CARD_SEEN_PREF, False))
        show = seen != current or ebbinghaus_unseen
        self.about_unread_dot.setVisible(show)
        if show:
            self._style_about_unread_dot()
            self._position_about_unread_dot()

    def eventFilter(self, obj, event):
        if obj is getattr(self, 'about_btn', None):
            try:
                resize_ev = QEvent.Type.Resize
                show_ev = QEvent.Type.Show
                palette_ev = QEvent.Type.PaletteChange
            except AttributeError:
                resize_ev = QEvent.Resize
                show_ev = QEvent.Show
                palette_ev = QEvent.PaletteChange
            etype = event.type()
            if etype in (resize_ev, show_ev, palette_ev):
                if etype == palette_ev:
                    self._style_about_unread_dot()
                self._position_about_unread_dot()
        return Dialog.eventFilter(self, obj, event)

    def _translate_standard_buttons(self, button_box):
        ok_btn = button_box.button(QDialogButtonBox.Ok)
        cancel_btn = button_box.button(QDialogButtonBox.Cancel)
        if ok_btn is not None:
            ok_btn.setText(_('Start Processing') if self.force_entire_book else _('OK'))
        if cancel_btn is not None:
            cancel_btn.setText(_('Cancel'))

    def on_op_button_clicked(self, btn):
        self.block_signals(True)
        if btn == self.no_conversion_button:
            self.input_combo.setCurrentIndex(-1)  # blank out the entry
            self.output_combo.setCurrentIndex(-1) # blank out the entry
        else:
            self._apply_locale_defaults_for_selected_direction(
                normalize_ui_language(self.prefs.get('ui_language', detect_calibre_ui_language())))
        self.block_signals(False)
        self.update_gui()
        # 勾选转换方向时重新关联符号（与地区默认联动一致）。
        self.symbol_profile_user_set = False
        self._apply_symbol_profile_default()

    def block_signals(self, state):
        # block or unblock the signals generated by these objects to avoid recursive calls
        self.input_combo.blockSignals(state)
        self.output_combo.blockSignals(state)
        self.use_target_phrases.blockSignals(state)
        self.use_jieba_segmentation.blockSignals(state)
        self.use_mediawiki_zhconv.blockSignals(state)
        self.no_conversion_button.blockSignals(state)
        self.trad_to_simp_button.blockSignals(state)
        self.simp_to_trad_button.blockSignals(state)
        self.trad_to_trad_button.blockSignals(state)
        self.file_source_button.blockSignals(state)
        self.seltext_source_button.blockSignals(state)
        self.book_source_button.blockSignals(state)
        self.quotation_trad_to_simp_button.blockSignals(state)
        self.quotation_simp_to_trad_button.blockSignals(state)
        self.quotation_no_change_button.blockSignals(state)
        self.text_dir_no_change_button.blockSignals(state)
        self.text_dir_horizontal_button.blockSignals(state)
        self.text_dir_vertical_button.blockSignals(state)
        self.update_punctuation.blockSignals(state)
        self.include_metadata.blockSignals(state)
        self.cjk_font_policy_combo.blockSignals(state)
        self.suffix_timestamp_format_combo.blockSignals(state)
        self.use_conversion_date.blockSignals(state)
        self.store_conversion_info_in_comments.blockSignals(state)
        self.bilingual_annotation.blockSignals(state)
        self.bilingual_mode_full_button.blockSignals(state)
        self.bilingual_mode_changed_button.blockSignals(state)
        self.force_pivot_conversion.blockSignals(state)
        self.enable_vision_ocr_enhancement.blockSignals(state)
        self.remove_embedded_fonts.blockSignals(state)
        self.remove_image_files.blockSignals(state)
        self.remove_leading_spaces.blockSignals(state)
        self.add_paragraph_gap.blockSignals(state)


    def set_to_preferences(self):
        # set the gui values to match those in the preferences
        self.block_signals(True)

        self.input_combo.setCurrentIndex(self.prefs['input_locale'])
        self.output_combo.setCurrentIndex(self.prefs['output_locale'])
        self.use_target_phrases.setChecked(bool(self.prefs.get('use_target_phrases', True)))
        self.use_jieba_segmentation.setChecked(bool(self.prefs.get('use_jieba_segmentation', True)))
        self.use_mediawiki_zhconv.setChecked(bool(self.prefs.get('use_mediawiki_zhconv', True)))

        if self.prefs['conversion_type'] == 0:
            self.no_conversion_button.setChecked(True)
        elif self.prefs['conversion_type'] == 1:
            self.trad_to_simp_button.setChecked(True)
        elif self.prefs['conversion_type'] == 2:
            self.simp_to_trad_button.setChecked(True)
        else:
            self.trad_to_trad_button.setChecked(True)

        if not self.force_entire_book:
            if self.prefs['input_source'] == 1:
                self.file_source_button.setChecked(True)
            elif self.prefs['input_source'] == 2:
                self.seltext_source_button.setChecked(True)
            else:
                self.book_source_button.setChecked(True)
        else:
            self.book_source_button.setChecked(True)
            self.file_source_button.setChecked(False)
            self.seltext_source_button.setChecked(False)

        if self.prefs['quotation_type'] == 1:
            self.quotation_trad_to_simp_button.setChecked(True)
        elif self.prefs['quotation_type'] == 2:
            self.quotation_simp_to_trad_button.setChecked(True)
        else:
            self.quotation_no_change_button.setChecked(True)

        self._set_output_orientation_index(self.prefs['output_orientation'])
        self.update_punctuation.setChecked(self.prefs['update_punctuation'])
        self.include_metadata.setChecked(bool(self.prefs.get('include_metadata', True)))
        policy = normalize_cjk_font_policy(self.prefs.get('cjk_font_policy', 'keep'))
        policy_idx = self.cjk_font_policy_combo.findData(policy)
        self.cjk_font_policy_combo.setCurrentIndex(max(0, policy_idx))
        suffix_fmt = normalize_suffix_timestamp_format(
            self.prefs.get('suffix_timestamp_format'),
            append_conversion_suffix=self.prefs.get(
                'append_conversion_suffix', True))
        suffix_idx = self.suffix_timestamp_format_combo.findData(suffix_fmt)
        self.suffix_timestamp_format_combo.setCurrentIndex(max(0, suffix_idx))
        self.use_conversion_date.setChecked(bool(
            self.prefs.get('use_conversion_date', True)))
        self.store_conversion_info_in_comments.setChecked(bool(
            self.prefs.get('store_conversion_info_in_comments', True)))
        self.bilingual_annotation.setChecked(bool(
            self.prefs.get('bilingual_annotation', False)))
        self._set_bilingual_mode_value(
            self.prefs.get('bilingual_annotation_mode', 'full'))
        self.force_pivot_conversion.setChecked(bool(
            self.prefs.get('force_pivot_conversion', True)))
        self.remove_embedded_fonts.setChecked(bool(
            self.prefs.get('remove_embedded_fonts', False)))
        self.remove_image_files.setChecked(bool(
            self.prefs.get('remove_image_files', False)))
        self.remove_leading_spaces.setChecked(bool(
            self.prefs.get('remove_leading_spaces', False)))
        self.add_paragraph_gap.setChecked(bool(
            self.prefs.get('add_paragraph_gap', False)))
        ocr_requested = bool(self.prefs.get('enable_vision_ocr_enhancement', False))
        ocr_supported = is_vision_ocr_supported()
        self._vision_ocr_unsupported_notice_pending = bool(ocr_requested and not ocr_supported)
        self.enable_vision_ocr_enhancement.setChecked(bool(
            ocr_requested and ocr_supported
            and not self.remove_image_files.isChecked()))

        self.block_signals(False)
        self._update_advanced_help_and_examples()


    def direction_changed(self):
        # callback when text direction changes
        # punctuation toggle is independent from text direction.
        self.update_gui()

    def update_gui(self):
        # callback to update other gui items when one changes
        show_trad_help = self.trad_to_trad_button.isChecked()
        if self.no_conversion_button.isChecked():
            self.input_combo.setEnabled(False)
            self.output_combo.setEnabled(False)
            self.input_combo.setToolTip('')
            self.output_combo.setToolTip('')
            self.output_region_label.setEnabled(False)
            self.input_region_label.setEnabled(False)
            self.style_group_box.setEnabled(False)

        elif self.trad_to_simp_button.isChecked():
            self.input_combo.setEnabled(True)
            self.output_combo.setEnabled(True)
            self.use_target_phrases.setEnabled(True)
            self.output_region_label.setEnabled(True)
            self.input_region_label.setEnabled(True)
            self.input_combo.setToolTip('')
            self.output_combo.setToolTip('')
            self.style_group_box.setEnabled(True)

        elif self.simp_to_trad_button.isChecked():
            self.input_combo.setEnabled(True)
            self.output_combo.setEnabled(True)
            self.input_combo.setToolTip('')
            self.output_combo.setToolTip('')
            self.output_region_label.setEnabled(True)
            self.input_region_label.setEnabled(True)
            self.style_group_box.setEnabled(True)

        elif self.trad_to_trad_button.isChecked():
            self.input_combo.setEnabled(True)
            self.output_combo.setEnabled(True)
            self.input_combo.setToolTip('')
            self.output_combo.setToolTip('')
            self.output_region_label.setEnabled(True)
            self.input_region_label.setEnabled(True)
            self.style_group_box.setEnabled(True)

        # Keep phrase option independent from conversion-direction toggles,
        # except Hong Kong ↔ Taiwan trad-to-trad (variant-only chain).
        if self._is_hk_tw_cross_conversion():
            self.use_target_phrases.blockSignals(True)
            self.use_target_phrases.setEnabled(False)
            self.use_target_phrases.setChecked(False)
            self.use_target_phrases.setToolTip('')
            self.use_target_phrases_help.setText(_(
                'Target phrases not available for Hong Kong ↔ Taiwan conversion. '
                'Only character variants are adjusted; regional wording is not swapped.'))
            self.use_target_phrases.blockSignals(False)
        else:
            self.use_target_phrases.setEnabled(True)
            self.use_target_phrases.setToolTip('')
            self._update_target_phrases_help_text()

        self.update_punctuation.blockSignals(True)
        self.update_punctuation.setEnabled(True)
        self.update_punctuation.blockSignals(False)

        if self.update_punctuation.isChecked():
            self.punc_settings_btn.setEnabled(True)
        else:
            self.punc_settings_btn.setEnabled(False)

        self.trad_to_trad_help_row.setVisible(show_trad_help)
        self.trad_to_trad_help.setVisible(show_trad_help)

        bilingual_enabled = not self.no_conversion_button.isChecked()
        self.bilingual_annotation.setEnabled(bilingual_enabled)
        self.bilingual_annotation_help_row.setEnabled(bilingual_enabled)
        self.bilingual_example_row.setEnabled(bilingual_enabled)
        self.bilingual_example_row.setVisible(bilingual_enabled)
        bilingual_mode_enabled = bool(
            bilingual_enabled and self.bilingual_annotation.isChecked())
        self.bilingual_mode_label.setEnabled(bilingual_mode_enabled)
        self.bilingual_mode_label_row.setEnabled(bilingual_mode_enabled)
        self.bilingual_mode_full_button.setEnabled(bilingual_mode_enabled)
        self.bilingual_mode_changed_button.setEnabled(bilingual_mode_enabled)
        self.bilingual_mode_label_row.setVisible(bilingual_mode_enabled)
        self.bilingual_mode_buttons_row.setVisible(bilingual_mode_enabled)

        force_pivot_enabled = bool(
            self.simp_to_trad_button.isChecked()
            and self.bilingual_annotation.isChecked())
        self.force_pivot_conversion.setEnabled(force_pivot_enabled)
        self.force_pivot_conversion_help_row.setEnabled(force_pivot_enabled)
        self._update_quotation_example()
        self._update_suffix_example()
        if bilingual_enabled:
            self._update_bilingual_example()
        self._update_conversion_info_comments_preview()
        self._sync_ocr_with_remove_images()
        if getattr(self, 'minimal_mode', False):
            self._apply_mode_visibility()


    def _apply_mode_visibility(self):
        minimal = bool(self.minimal_mode)
        self.ui_lang_label.setVisible(not minimal)
        self.ui_lang_combo.setVisible(not minimal)
        self.style_group_box.setVisible(not minimal)
        self.source_group_box.setVisible(not minimal and not self.force_entire_book)
        self.advanced_group_box.setVisible(not minimal)
        self._update_writing_mode_hint_text()
        self._update_script_detect_hint_text()
        keep_trad_to_trad = self.trad_to_trad_button.isChecked()
        self.trad_to_trad_button.setVisible((not minimal) or keep_trad_to_trad)
        if minimal and not keep_trad_to_trad:
            self.trad_to_trad_help_row.setVisible(False)
            self.trad_to_trad_help.setVisible(False)
        self.about_btn.setVisible(True)
        self.check_updates_btn.setVisible(True)
        self.refresh_about_unread_dot()
        self.mode_switch_btn.setText(
            _('Max config') if minimal else _('Minimal config'))
        self._set_mode_switch_icon()
        self.setWindowTitle(
            _('Minimal conversion') if minimal else _('Chinese Conversion'))

    def _enter_minimal_mode(self):
        self.minimal_mode = True
        self.update_gui()
        self._apply_mode_visibility()

    def _enter_full_mode(self):
        self.minimal_mode = False
        self.update_gui()
        self._apply_mode_visibility()

    def _toggle_config_mode(self):
        geometry = self.geometry()
        maximized = self.isMaximized()
        if self.minimal_mode:
            self._enter_full_mode()
        else:
            self._enter_minimal_mode()
        if maximized:
            self.showMaximized()
        else:
            self.setGeometry(geometry)
        fit_dialog_to_available_screen(self)

    def _set_mode_switch_icon(self):
        if getattr(self, 'mode_switch_btn', None) is None:
            return
        icon = _calibre_icon('config.png')
        if icon is not None and not icon.isNull():
            self.mode_switch_btn.setIcon(icon)
            self.mode_switch_btn.setIconSize(QSize(16, 16))

    def _ok_clicked(self):
        # save current settings into preferences and close dialog
        self._ensure_vision_ocr_supported_before_accept()
        self.savePrefs()
        self.accept()


    def _reject_clicked(self):
        # restore initial settings and close dialog
        self.set_to_preferences()
        self.update_gui()
        self.reject()


    def _show_vision_ocr_unsupported_notice(self):
        show_notice(
            self,
            _('Vision OCR unsupported'),
            _('Vision OCR unsupported message'),
            show=True)


    def _set_vision_ocr_checked(self, checked):
        self.enable_vision_ocr_enhancement.blockSignals(True)
        self.enable_vision_ocr_enhancement.setChecked(bool(checked))
        self.enable_vision_ocr_enhancement.blockSignals(False)


    def _on_vision_ocr_toggled(self, checked):
        if not checked or is_vision_ocr_supported():
            return
        self._set_vision_ocr_checked(False)
        self._vision_ocr_unsupported_notice_pending = False
        self._show_vision_ocr_unsupported_notice()


    def _update_vision_ocr_help_text(self):
        if self.remove_image_files.isChecked():
            self.vision_ocr_help.setText(_(
                'Vision OCR disabled because images removed'))
        else:
            self.vision_ocr_help.setText(_('Vision OCR help'))
        self.enable_vision_ocr_enhancement.setToolTip('')


    def _on_remove_image_files_toggled(self, _checked=False):
        self._sync_ocr_with_remove_images()


    def _sync_ocr_with_remove_images(self):
        remove_images = self.remove_image_files.isChecked()
        self.enable_vision_ocr_enhancement.setEnabled(not remove_images)
        if remove_images and self.enable_vision_ocr_enhancement.isChecked():
            self._set_vision_ocr_checked(False)
        self._update_vision_ocr_help_text()


    def _ensure_vision_ocr_supported_before_accept(self):
        if is_vision_ocr_supported():
            return
        if self.enable_vision_ocr_enhancement.isChecked():
            self._set_vision_ocr_checked(False)
            self._vision_ocr_unsupported_notice_pending = True
        if self._vision_ocr_unsupported_notice_pending:
            self._vision_ocr_unsupported_notice_pending = False
            self._show_vision_ocr_unsupported_notice()


    def punc_settings_btn_clicked(self):
        # open the punctuation dialog
        self.punctuation_dialog.exec_()


    def on_button_toggled(self, checked):
        # The whole file radio button changed state
        if not checked:
            # set direction to no change
            # disable text direction changes
            self._set_output_orientation_index(0)
            self._set_text_direction_enabled(False)
        else:
            self._set_text_direction_enabled(True)
        # 转换范围变化会重置文字方向；同步刷新符号建议，
        # 使引号仍随当前简繁方向保持关联（标点在方向=不更改时关闭）。
        self._apply_symbol_profile_default()

    def savePrefs(self):
        # save the current settings into the preferences
        self.prefs['ui_language'] = normalize_ui_language(
            self.ui_lang_combo.currentIndex())
        self.prefs['profile_ui_language'] = self.prefs['ui_language']
        self.prefs['has_user_preferences'] = True
        self.prefs['input_locale'] = self.input_combo.currentIndex()
        self.prefs['output_locale'] = self.output_combo.currentIndex()
        # Persist current locale choices as explicit user preferences.
        self.input_locale_user_set = True
        self.output_locale_user_set = True
        self.prefs['input_locale_user_set'] = True
        self.prefs['output_locale_user_set'] = True

        if self.trad_to_simp_button.isChecked():
            self.prefs['conversion_type'] = 1
        elif self.simp_to_trad_button.isChecked():
            self.prefs['conversion_type'] = 2
        elif self.trad_to_trad_button.isChecked():
            self.prefs['conversion_type'] = 3
        else:
            self.prefs['conversion_type'] = 0

        if self.force_entire_book:
            self.prefs['input_source'] = 0
        elif self.file_source_button.isChecked():
            self.prefs['input_source'] = 1
        elif self.seltext_source_button.isChecked():
            self.prefs['input_source'] = 2
        else:
            self.prefs['input_source'] = 0

        self.prefs['use_target_phrases'] = self.use_target_phrases.isChecked()
        self.prefs['use_jieba_segmentation'] = self.use_jieba_segmentation.isChecked()
        self.prefs['use_mediawiki_zhconv'] = self.use_mediawiki_zhconv.isChecked()

        if self.quotation_trad_to_simp_button.isChecked():
            self.prefs['quotation_type'] = 1
        elif self.quotation_simp_to_trad_button.isChecked():
            self.prefs['quotation_type'] = 2
        else:
            self.prefs['quotation_type'] = 0

        self.prefs['output_orientation'] = self._output_orientation_index()
        # Once user runs conversion with current settings, persist this as
        # recent preferred orientation and avoid language-based auto-overrides.
        self.output_orientation_user_set = True
        self.prefs['output_orientation_user_set'] = True
        self.prefs['symbol_profile_user_set'] = self.symbol_profile_user_set
        self.prefs['update_punctuation'] = self.update_punctuation.isChecked()
        self.prefs['include_metadata'] = self.include_metadata.isChecked()
        self.prefs['cjk_font_policy'] = self._cjk_font_policy_value()
        suffix_fmt = self._suffix_timestamp_format_value()
        self.prefs['suffix_timestamp_format'] = suffix_fmt
        self.prefs['append_conversion_suffix'] = suffix_timestamp_enabled(
            suffix_fmt)
        self.prefs['use_conversion_date'] = self.use_conversion_date.isChecked()
        self.prefs['store_conversion_info_in_comments'] = (
            self.store_conversion_info_in_comments.isChecked())
        self.prefs['bilingual_annotation'] = (
            self.bilingual_annotation.isChecked()
            and not self.no_conversion_button.isChecked())
        self.prefs['bilingual_annotation_mode'] = self._bilingual_mode_value()
        self.prefs['force_pivot_conversion'] = bool(
            self.force_pivot_conversion.isChecked()
            and self.bilingual_annotation.isChecked()
            and self.simp_to_trad_button.isChecked())
        self.prefs['remove_embedded_fonts'] = (
            self.remove_embedded_fonts.isChecked())
        self.prefs['remove_image_files'] = self.remove_image_files.isChecked()
        self.prefs['remove_leading_spaces'] = (
            self.remove_leading_spaces.isChecked())
        self.prefs['add_paragraph_gap'] = self.add_paragraph_gap.isChecked()
        self.prefs['enable_vision_ocr_enhancement'] = (
            self.enable_vision_ocr_enhancement.isChecked()
            and is_vision_ocr_supported()
            and not self.remove_image_files.isChecked())


    def getRegex(self):
        # getter for the punctuation conversion regular expression object
        return self.punctuation_dialog.getRegex()


def _calibre_icon(filename):
    '''Load one of Calibre's own icons, such as config.png.'''
    loader = getattr(QIcon, 'ic', None)
    if loader is None:
        return QIcon()
    try:
        icon = loader(filename)
    except Exception:
        return QIcon()
    if icon is None:
        return QIcon()
    return icon


def _dialog_standard_icon(widget, pixmap_name):
    '''Calibre's dialog check (ok.png) or the close mark, from the current style.'''
    style = widget.style()
    pixmap = getattr(QStyle, pixmap_name, None)
    if pixmap is None:
        enum = getattr(QStyle, 'StandardPixmap', None)
        pixmap = getattr(enum, pixmap_name, None) if enum is not None else None
    icon = QIcon()
    if pixmap is not None:
        try:
            icon = style.standardIcon(pixmap)
        except TypeError:
            icon = style.standardIcon(pixmap, None, widget)
    if icon is not None and not icon.isNull():
        return icon
    loader = getattr(QIcon, 'ic', None)
    if loader is None:
        return QIcon()
    filename = 'ok.png' if pixmap_name == 'SP_DialogOkButton' else 'window-close.png'
    try:
        return loader(filename)
    except Exception:
        return QIcon()


class LibraryConversionStatusDialog(QDialog):
    '''Processing / complete status and text preview when converting library books.'''

    # Fixed one-line status rows under the progress bar (stable layout).
    _STATUS_FIELD_KEYS = ('book', 'stage', 'percent', 'elapsed', 'eta', 'chars')

    def showEvent(self, event):
        super().showEvent(event)
        schedule_dialog_screen_fit(self)

    def __init__(self, parent, ocr_enabled=True):
        QDialog.__init__(self, parent)
        self.setWindowTitle(_('Chinese Conversion'))
        self.setMinimumSize(LIBRARY_STATUS_DIALOG_SIZE)
        self.resize(LIBRARY_STATUS_DIALOG_SIZE)
        self._processing = True
        self._ocr_enabled = bool(ocr_enabled)

        layout = QVBoxLayout(self)
        configure_layout(layout, 'dialog')

        self.headline = QLabel()
        font = self.headline.font()
        font.setBold(True)
        self.headline.setFont(font)
        layout.addWidget(self.headline)

        self.progress_bar = QProgressBar(self)
        self.progress_bar.setRange(0, 1)
        self.progress_bar.setValue(0)
        layout.addWidget(self.progress_bar)

        # Dedicated one-line regions so length changes do not reflow/wrap.
        # Keep rows compact so the log preview gets more vertical space.
        self.status_labels = {}
        status_panel = QWidget(self)
        status_layout = QVBoxLayout(status_panel)
        status_layout.setContentsMargins(0, 0, 0, 0)
        status_layout.setSpacing(0)
        line_height = max(self.fontMetrics().height(), 1)
        for key in self._STATUS_FIELD_KEYS:
            label = QLabel(status_panel)
            label.setWordWrap(False)
            label.setTextInteractionFlags(Qt.TextSelectableByMouse)
            label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
            label.setMinimumHeight(line_height)
            label.setMaximumHeight(line_height)
            status_layout.addWidget(label)
            self.status_labels[key] = label
        status_panel.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        status_panel.setMaximumHeight(line_height * len(self._STATUS_FIELD_KEYS))
        # Compatibility alias used by older call sites / mental model.
        self.status_label = self.status_labels['book']
        layout.addWidget(status_panel)

        self.preview = QPlainTextEdit(self)
        self.preview.setReadOnly(True)
        self.preview.setMinimumHeight(400)
        log_font = self.preview.font()
        log_font.setFixedPitch(True)
        log_font.setFamily('Menlo')
        mono = getattr(log_font, 'Monospace', None)
        if mono is None:
            hint = getattr(log_font, 'StyleHint', None)
            mono = getattr(hint, 'Monospace', None) if hint is not None else None
        if mono is not None:
            log_font.setStyleHint(mono)
        self.preview.setFont(log_font)
        wrap_mode = getattr(QPlainTextEdit, 'NoWrap', None)
        if wrap_mode is None:
            wrap_mode = QPlainTextEdit.LineWrapMode.NoWrap
        self.preview.setLineWrapMode(wrap_mode)
        layout.addWidget(self.preview, stretch=1)
        self._last_progress_log = None
        self._last_progress_log_key = None
        self._last_progress_book = None

        self.button_box = QDialogButtonBox(QDialogButtonBox.Close)
        self.hide_btn = self.button_box.addButton(
            _('Hide'), QDialogButtonBox.ActionRole)
        self.hide_btn.clicked.connect(self._hide_while_processing)
        self.close_btn = self.button_box.button(QDialogButtonBox.Close)
        self.close_btn.setEnabled(False)
        self.close_btn.setText(_('Close'))
        self._sync_close_button_icon()
        self.button_box.rejected.connect(self.reject)
        layout.addWidget(self.button_box)
        apply_dialog_stylesheet(self)

        self.set_processing()

    def _set_status_fields(self, fields):
        '''Update fixed status rows; missing keys become blank (row kept).'''
        fields = fields or {}
        for key in self._STATUS_FIELD_KEYS:
            label = self.status_labels[key]
            text = fields.get(key) or ''
            label.setText(text)
            label.setToolTip(text)

    def _set_status_message(self, message):
        '''Single summary message on the first row; clear the rest.'''
        self._set_status_fields({'book': message or ''})

    def set_processing(self):
        self._processing = True
        self.headline.setText(_('Processing progress'))
        self._set_status_message(_('Preparing background conversion…'))
        self.hide_btn.setEnabled(True)
        self.hide_btn.setVisible(True)
        self.close_btn.setEnabled(False)
        self._sync_close_button_icon()

    def _sync_close_button_icon(self):
        '''A check while finished, so the button does not look like a failure.'''
        done = not self._processing and self.close_btn.isEnabled()
        icon = _dialog_standard_icon(
            self, 'SP_DialogOkButton' if done else 'SP_DialogCloseButton')
        if icon is not None and not icon.isNull():
            self.close_btn.setIcon(icon)

    def set_complete(self, completed_images=None):
        self._processing = False
        self.headline.setText(_('Processing progress'))
        if completed_images is None or not self._ocr_enabled:
            self._set_status_message(_('Processing complete'))
        else:
            self._set_status_message(
                _('OCR completed status').format(completed_images))
        self.progress_bar.setValue(self.progress_bar.maximum())
        self.hide_btn.setEnabled(False)
        self.hide_btn.setVisible(False)
        self.close_btn.setEnabled(True)
        self._sync_close_button_icon()

    def apply_translations(self):
        self.setWindowTitle(_('Chinese Conversion'))
        self.hide_btn.setText(_('Hide'))
        self.close_btn.setText(_('Close'))
        self._sync_close_button_icon()
        self.headline.setText(_('Processing progress'))
        if self.close_btn.isEnabled():
            if not self.status_label.text():
                self._set_status_message(_('Processing complete'))
        else:
            if not self.status_label.text():
                self._set_status_message(_('Preparing background conversion…'))

    @pyqtSlot(int, int, object)
    def set_progress(self, current, total, message):
        total = max(int(total or 0), 1)
        current = max(0, min(int(current or 0), total))
        self.progress_bar.setRange(0, total)
        self.progress_bar.setValue(current)
        book_key = None
        log_key = None
        text = ''
        if isinstance(message, dict):
            self._set_status_fields(message)
            text = message.get('log') or ''
            book_key = message.get('book') or ''
            log_key = message.get('log_key')
            if log_key is None:
                log_key = text
        else:
            text = message or _('Processing…')
            self._set_status_message(text)
            log_key = text
        # Status rows track every tick; the log only records meaningful stage
        # changes (html 1/25…25/25 collapse to one line; bare 0%/100% skipped).
        if text and log_key != self._last_progress_log_key:
            if (
                book_key
                and self._last_progress_book
                and book_key != self._last_progress_book
            ):
                self.preview.appendPlainText('')
            if book_key:
                self._last_progress_book = book_key
            self._last_progress_log = text
            self._last_progress_log_key = log_key
            self.preview.appendPlainText(text)
            self.preview.verticalScrollBar().setValue(
                self.preview.verticalScrollBar().maximum())

    def _hide_while_processing(self):
        self.log_processing(format_log_note(
            _('Background conversion is still running. You can reopen this window when processing completes.')))
        self.hide()

    def reject(self):
        if self._processing:
            self._hide_while_processing()
            return
        super().reject()

    def closeEvent(self, event):
        if self._processing:
            self._hide_while_processing()
            event.ignore()
            return
        super().closeEvent(event)

    def append_preview(self, text):
        self.preview.appendPlainText(text)
        self.preview.verticalScrollBar().setValue(
            self.preview.verticalScrollBar().maximum())

    def log_processing(self, message):
        self.append_preview(message)

    def log_result(self, message):
        self.append_preview(message)


class PuncuationDialog(Dialog):

    def showEvent(self, event):
        super().showEvent(event)
        schedule_dialog_screen_fit(self)

    def __init__(self, parent, prefs, punc_dict, default_omitted_puncuation):
        self.prefs = prefs
        self.punc_dict = punc_dict
        self.default_omitted_puncuation = default_omitted_puncuation
        self.parent = parent
        self.puncSettings = set()
        Dialog.__init__(self, _('Chinese Punctuation'), 'chinese_conversion_punctuation_dialog', parent)


    def setup_ui(self):
        self.punc_setting = {}
        self.checkbox_dict = {}

        layout = QVBoxLayout(self)
        self.setLayout(layout)
        configure_layout(layout, 'dialog')

        self.scrollArea = QScrollArea(self)
        polish_scroll_area(self.scrollArea)
        self.scrollArea.setWidgetResizable(True)

        self.scrollContentWidget = QWidget(self.scrollArea)
        self.scrollArea.setWidget(self.scrollContentWidget)
        widgetLayout = QVBoxLayout(self.scrollContentWidget)
        configure_layout(widgetLayout, 'sections')

        layout.addWidget(self.scrollArea, stretch=1)

        self.punctuation_group_box = QGroupBox(_('Punctuation'))
        widgetLayout.addWidget(self.punctuation_group_box)


        self.punctuation_group_box_layout = QVBoxLayout()
        configure_layout(self.punctuation_group_box_layout, 'section')
        self.punctuation_group_box.setLayout(self.punctuation_group_box_layout)

        for x in self.punc_dict:
            str = x + " <-> " + self.punc_dict[x]
            widget = QCheckBox(str)
            self.checkbox_dict[x] = widget
            self.punctuation_group_box_layout.addWidget(widget)
            if x in self.prefs['punc_omits']:
                widget.setChecked(False)
            else:
                widget.setChecked(True)


        self.button_box_settings = QDialogButtonBox()
        self.clearall_button = self.button_box_settings.addButton(
            _('Clear All'), QDialogButtonBox.ActionRole)
        self.setall_button = self.button_box_settings.addButton(
            _('Set All'), QDialogButtonBox.ActionRole)
        self.default_button = self.button_box_settings.addButton(
            _('Default'), QDialogButtonBox.ActionRole)
        self.button_box_settings.clicked.connect(self._action_clicked)
        layout.addWidget(self.button_box_settings)

        layout.addWidget(make_section_divider(self))
        self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.button_box.accepted.connect(self._ok_clicked)
        self.button_box.rejected.connect(self._reject_clicked)
        layout.addWidget(self.button_box)
        apply_dialog_stylesheet(self)
        self.apply_translations()

    def apply_translations(self):
        self.setWindowTitle(_('Chinese Punctuation'))
        self.punctuation_group_box.setTitle(_('Punctuation'))
        self.clearall_button.setText(_('Clear All'))
        self.setall_button.setText(_('Set All'))
        self.default_button.setText(_('Default'))
        ok_btn = self.button_box.button(QDialogButtonBox.Ok)
        cancel_btn = self.button_box.button(QDialogButtonBox.Cancel)
        if ok_btn is not None:
            ok_btn.setText(_('OK'))
        if cancel_btn is not None:
            cancel_btn.setText(_('Cancel'))

    def savePrefs(self):
        setting = ""
        for x in self.puncSettings:
            setting = setting + x
        self.prefs['punc_omits'] = setting


    def _ok_clicked(self):
        self.puncSettings.clear()
        # Loop through and update set of unchecked items
        for x in self.checkbox_dict.keys():
            if not self.checkbox_dict[x].isChecked():
                self.puncSettings.add(x)
        self.savePrefs()
        self.accept()


    def _reject_clicked(self):
        # Restore back to values when first opened
        # This will be the same as the preferences
        ## loop through all checkboxes
        for x in self.checkbox_dict.keys():
            self.checkbox_dict[x].blockSignals(True)
            if x in self.prefs['punc_omits']:
                self.checkbox_dict[x].setChecked(False)
            else:
                self.checkbox_dict[x].setChecked(True)
            self.checkbox_dict[x].blockSignals(False)
        self.reject()


    def _action_clicked(self, button):
        ## Find out which button is pressed
        if button is self.clearall_button:
            ## loop through all checkboxes and unset
            for x in self.checkbox_dict.values():
                x.blockSignals(True)
                x.setChecked(False)
                x.blockSignals(False)

        elif button is self.setall_button:
            ## loop through all checkboxes and set
            for x in self.checkbox_dict.values():
                x.blockSignals(True)
                x.setChecked(True)
                x.blockSignals(False)

        elif button is self.default_button:
            ## loop through all checkboxes
            for x in self.checkbox_dict.keys():
                self.checkbox_dict[x].blockSignals(True)
                if x in self.default_omitted_puncuation:
                    self.checkbox_dict[x].setChecked(False)
                else:
                    self.checkbox_dict[x].setChecked(True)
                self.checkbox_dict[x].blockSignals(False)

