# -*- coding: utf-8 -*-
"""Keep a visible marker when an image-only footnote link loses its icon."""

from __future__ import absolute_import, division, print_function, unicode_literals

import re

EPUB_TYPE_ATTR = '{http://www.idpf.org/2007/ops}type'
_FALLBACK_MARKER = u'\u6ce8'
_NUMBER_RE = re.compile(r'(\d+)')


def footnote_marker_text(fragment):
    """Last integer in a note fragment, or 注 when there is none."""
    if not fragment:
        return _FALLBACK_MARKER
    numbers = _NUMBER_RE.findall(fragment)
    if numbers:
        return numbers[-1]
    return _FALLBACK_MARKER


def _local_name(tag):
    if not isinstance(tag, str):
        return ''
    if '}' in tag:
        tag = tag.rsplit('}', 1)[-1]
    return tag.lower()


def _attr_local_name(key):
    if not isinstance(key, str):
        return ''
    if '}' in key:
        key = key.rsplit('}', 1)[-1]
    return key.lower()


def _is_note_reference(el):
    attrib = getattr(el, 'attrib', None) or {}
    for key, val in attrib.items():
        local = _attr_local_name(key)
        text = val or ''
        if local == 'class' and 'footnote' in text.lower():
            return True
        if key == EPUB_TYPE_ATTR or local == 'epub:type':
            if 'noteref' in text.lower().split():
                return True
    return False


def _fragment(href):
    if not href or '#' not in href:
        return None
    frag = href.partition('#')[2]
    if not frag:
        return None
    return frag


def _resource_href(el):
    """Src or href of an img / svg image, or None when el is not one."""
    local = _local_name(getattr(el, 'tag', None))
    attrib = getattr(el, 'attrib', None) or {}
    if local == 'img':
        return attrib.get('src') or ''
    if local == 'image':
        for key, val in attrib.items():
            if _attr_local_name(key) in ('href', 'src') and val:
                return val
        return ''
    return None


def _is_removed_image(el, image_names, resolve_name):
    href = _resource_href(el)
    if not href:
        return False
    try:
        name = resolve_name(href)
    except Exception:
        return False
    return bool(name) and name in image_names


def _only_removed_images(el, image_names, resolve_name):
    if (getattr(el, 'text', None) or '').strip():
        return False
    children = list(el)
    if not children:
        return False
    for child in children:
        if (getattr(child, 'tail', None) or '').strip():
            return False
        if not _is_removed_image(child, image_names, resolve_name):
            return False
    return True


def mark_image_only_footnote_links(root, image_names, resolve_name):
    """Put a text marker on footnote links whose only content is a removed image.

    The marker is stored as the anchor text so it remains after the image
    element is deleted. Returns True when at least one anchor changed.
    """
    if root is None or not image_names:
        return False
    targets = set(image_names)
    changed = False
    for el in root.iter():
        if _local_name(getattr(el, 'tag', None)) != 'a':
            continue
        if not _is_note_reference(el):
            continue
        frag = _fragment((getattr(el, 'attrib', None) or {}).get('href') or '')
        if not frag:
            continue
        if not _only_removed_images(el, targets, resolve_name):
            continue
        el.text = footnote_marker_text(frag)
        changed = True
    return changed
