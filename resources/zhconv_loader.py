# -*- coding: utf-8 -*-
"""Lazy loader for vendored MediaWiki zhconv (gumblex/zhconv)."""

from __future__ import print_function

import json
import os
import sys

ZHCONV_VERSION = '1.4.3'
ZHCONV_PACKAGE = 'calibre_plugins.chinese_text_conversion.resources.zhconv'

# OpenCC already converts characters and its own regional phrases.
# After that, only these Wikipedia word lists are applied. zh2Hant / zh2Hans
# are character tables and are not used here.
_REGIONAL_TABLES = {
    'zh-tw': 'zh2TW',
    'zh-hk': 'zh2HK',
    'zh-mo': 'zh2HK',
    'zh-cn': 'zh2CN',
    'zh-sg': 'zh2SG',
    'zh-my': 'zh2SG',
}

_zhconv_module = None
_zhconv_failed = False
_phrase_cache = {}


def _resources_dir():
    return os.path.dirname(os.path.abspath(__file__))


def _bundled_zhconv_dir():
    return os.path.join(_resources_dir(), 'zhconv')


def _read_dict_bytes():
    """Read zhcdict.json from the plugin zip or filesystem (zip-safe)."""
    try:
        data = get_resources('resources/zhconv/zhcdict.json')  # noqa: F821
    except Exception:
        data = None
    if data:
        return data

    try:
        import pkgutil
        data = pkgutil.get_data(ZHCONV_PACKAGE, 'zhcdict.json')
    except Exception:
        data = None
    if data:
        return data

    fs_path = os.path.join(_bundled_zhconv_dir(), 'zhcdict.json')
    if os.path.isfile(fs_path):
        with open(fs_path, 'rb') as handle:
            return handle.read()
    return None


def _ensure_import_path():
    bundled = _bundled_zhconv_dir()
    parent = _resources_dir()
    # Prefer package import via calibre_plugins...resources.zhconv when installed.
    # For scripts / unit tests, allow resources/ on sys.path.
    if parent not in sys.path:
        sys.path.insert(0, parent)
    return bundled


def _inject_dictionary(module):
    """Load MediaWiki tables without relying on pkg_resources in a plugin zip."""
    if getattr(module, 'zhcdicts', None) is not None:
        return True
    raw = _read_dict_bytes()
    if not raw:
        return False
    zhcdicts = json.loads(raw.decode('utf-8'))
    zhcdicts['SIMPONLY'] = frozenset(zhcdicts['SIMPONLY'])
    zhcdicts['TRADONLY'] = frozenset(zhcdicts['TRADONLY'])
    module.zhcdicts = zhcdicts
    return True


def get_zhconv():
    """
    Return the vendored zhconv.zhconv module, or None if unavailable.
    Loads conversion tables via get_resources when running inside Calibre.
    """
    global _zhconv_module, _zhconv_failed
    if _zhconv_module is not None:
        return _zhconv_module
    if _zhconv_failed:
        return None

    try:
        _ensure_import_path()
        try:
            from calibre_plugins.chinese_text_conversion.resources.zhconv import (
                zhconv as module)
        except Exception:
            from zhconv import zhconv as module  # resources/ on sys.path
        if not _inject_dictionary(module):
            raise RuntimeError('zhcdict.json missing from plugin resources')
        _zhconv_module = module
        return _zhconv_module
    except Exception:
        _zhconv_failed = True
        return None


def has_regional_locale(locale):
    """True when this locale has a Wikipedia word list beyond character conversion."""
    return locale in _REGIONAL_TABLES


def _regional_phrases(module, locale):
    table = _REGIONAL_TABLES.get(locale)
    if not table:
        return None
    cached = _phrase_cache.get(table)
    if cached is not None:
        return cached
    raw = {}
    dictionaries = getattr(module, 'zhcdicts', None) or {}
    raw = dictionaries.get(table) or {}
    phrases = {}
    prefixes = set()
    for key, value in raw.items():
        if not key or len(key) < 2 or key == value:
            continue
        phrases[key] = value
        for index in range(len(key)):
            prefixes.add(key[:index + 1])
    cached = (phrases, frozenset(prefixes))
    _phrase_cache[table] = cached
    return cached


def _match_phrases(text, phrases, prefixes):
    """Longest match over a word list. Characters with no word hit stay put."""
    pieces = []
    length = len(text)
    pos = 0
    while pos < length:
        index = pos
        frag = text[pos]
        chosen = None
        chosen_at = 0
        while index < length and frag in prefixes:
            if frag in phrases:
                chosen = phrases[frag]
                chosen_at = index
            index += 1
            frag = text[pos:index + 1]
        if chosen is None:
            pieces.append(text[pos])
            pos += 1
        else:
            pieces.append(chosen)
            pos = chosen_at + 1
    return ''.join(pieces)


def convert_text(text, locale, update=None):
    """Apply Wikipedia regional words after OpenCC, or return text unchanged.

    Character tables (zh2Hant / zh2Hans) are not applied. OpenCC has already
    chosen those glyphs. update wins on the same key, so extension targets
    stay intact when a regional word would rewrite them.
    """
    if text is None or locale is None:
        return text
    module = get_zhconv()
    if module is None:
        return text
    try:
        packed = _regional_phrases(module, locale)
        if not packed:
            return text
        phrases, prefixes = packed
        if update:
            phrases = dict(phrases)
            extra = set()
            for key, value in update.items():
                if not key:
                    continue
                phrases[key] = value
                for index in range(len(key)):
                    extra.add(key[:index + 1])
            if extra:
                prefixes = prefixes | extra
        if not phrases:
            return text
        return _match_phrases(text, phrases, prefixes)
    except Exception:
        return text


def is_available():
    return get_zhconv() is not None
