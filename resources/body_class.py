# -*- coding: utf-8 -*-
"""Add body.calibre-chinese_text without rewriting later attributes."""

from __future__ import absolute_import, division, print_function, unicode_literals

import re

BODY_CLASS_TOKEN = 'calibre-chinese_text'

# Require a real class attribute. A preceding word, hyphen, or colon means
# this is a different name such as data-class or xml:class.
_CLASS_ATTR_RE = re.compile(
    r"""(?<![\w:-])(class\s*=\s*)(['"])(.*?)\2""",
    re.IGNORECASE | re.DOTALL)
_BODY_TAG_RE = re.compile(r'(?i)<body\b')


def _class_value(attrs):
    """Return the parsed class value, or None when the tag has no class."""
    for name, value in attrs or ():
        if (name or '').lower() == 'class':
            return value or ''
    return None


def append_calibre_chinese_text_class(tag_text, attrs):
    """Return tag_text with calibre-chinese_text on the body class.

    attrs is the parser's (name, value) list. Only an attribute named class
    is updated. Other attributes stay as they were in the raw start tag.
    """
    if not tag_text:
        return tag_text
    class_val = _class_value(attrs)
    if class_val is None:
        insertion = ' class="%s"' % BODY_CLASS_TOKEN
        return _BODY_TAG_RE.sub(
            lambda match: match.group(0) + insertion, tag_text, count=1)
    if BODY_CLASS_TOKEN in class_val.split():
        return tag_text

    def repl(match):
        prefix, quote, raw_val = match.group(1), match.group(2), match.group(3)
        inner = (raw_val + ' ' + BODY_CLASS_TOKEN).strip()
        return '%s%s%s%s' % (prefix, quote, inner, quote)

    updated, count = _CLASS_ATTR_RE.subn(repl, tag_text, count=1)
    if count:
        return updated
    return tag_text
