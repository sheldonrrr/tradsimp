# -*- coding: utf-8 -*-
"""Add a small gap between paragraphs when the book does not already have one.

The gap is a single margin-bottom of 0.8em, a common small paragraph space.
A paragraph that already has a vertical margin greater than 0 is left alone,
so running the conversion again does not stack another gap on top.
"""

from __future__ import absolute_import, division, print_function, unicode_literals

import re

PARAGRAPH_GAP = '0.8em'
PARAGRAPH_GAP_STYLE_ID = 'ctc-paragraph-gap'

_P_OPEN_RE = re.compile(r'<p\b([^<>]*)>', re.IGNORECASE)
_ATTR_RE = re.compile(
    r'''(?P<name>class|id|style)\s*=\s*(?:(?P<q>['"])(?P<quoted>.*?)(?P=q)|(?P<bare>[^\s>]+))''',
    re.IGNORECASE | re.DOTALL)
_STYLE_BLOCK_RE = re.compile(
    r'(<style\b[^>]*>)(.*?)(</style>)', re.IGNORECASE | re.DOTALL)
_PSEUDO_RE = re.compile(r'::?[a-zA-Z_-]+(?:\([^)]*\))?')
_LENGTH_RE = re.compile(
    r'^(-?(?:\d+\.?\d*|\.\d+))([a-z%]*)$', re.IGNORECASE)
_ZERO_LENGTHS = frozenset((
    '0', '0px', '0em', '0rem', '0pt', '0pc', '0ex', '0ch', '0%',
    '0cm', '0mm', '0in',
))


def _attr(attrs, name):
    for match in _ATTR_RE.finditer(attrs or ''):
        if match.group('name').lower() != name:
            continue
        value = match.group('quoted')
        if value is None:
            value = match.group('bare') or ''
        return value
    return None


def collect_paragraph_marks(html):
    """Class names, ids, and whether any <p> exists."""
    classes = set()
    ids = set()
    found = False
    for match in _P_OPEN_RE.finditer(html or ''):
        found = True
        attrs = match.group(1) or ''
        class_value = _attr(attrs, 'class')
        if class_value:
            classes.update(part for part in class_value.split() if part)
        id_value = _attr(attrs, 'id')
        if id_value:
            ids.add(id_value.strip())
    return classes, ids, found


def _classify_length(value):
    """'zero', 'positive', or 'other' for one CSS length or keyword."""
    text = (value or '').strip().lower()
    if not text:
        return 'zero'
    if text in _ZERO_LENGTHS:
        return 'zero'
    match = _LENGTH_RE.match(text)
    if not match:
        return 'other'
    number = float(match.group(1))
    if number > 0:
        return 'positive'
    if number == 0:
        return 'zero'
    return 'other'


def _shorthand_vertical(value):
    parts = (value or '').split()
    if not parts:
        return 'zero', 'zero'
    if len(parts) == 1:
        kind = _classify_length(parts[0])
        return kind, kind
    if len(parts) == 2:
        kind = _classify_length(parts[0])
        return kind, kind
    if len(parts) == 3:
        return _classify_length(parts[0]), _classify_length(parts[2])
    return _classify_length(parts[0]), _classify_length(parts[2])


def _declarations(body):
    """Yield property, value pairs. Ignores comments and nested blocks."""
    text = re.sub(r'/\*.*?\*/', '', body or '', flags=re.DOTALL)
    for chunk in text.split(';'):
        if ':' not in chunk:
            continue
        name, value = chunk.split(':', 1)
        name = name.strip().lower()
        value = value.strip()
        if name and value:
            yield name, value


def vertical_margin_state(body):
    """'gap' when top or bottom spacing is already greater than 0, else 'none'.

    Keywords such as auto or inherit also count as 'gap' so they are not
    replaced. Zero and a missing margin count as 'none'.
    """
    top = 'none'
    bottom = 'none'

    def remember(side, kind):
        if kind == 'zero':
            return 'zero'
        if kind == 'positive':
            return 'positive'
        return 'other'

    for name, value in _declarations(body):
        if name == 'margin':
            top_kind, bottom_kind = _shorthand_vertical(value)
            top = remember('top', top_kind)
            bottom = remember('bottom', bottom_kind)
        elif name in ('margin-top', 'margin-block-start'):
            top = remember('top', _classify_length(value))
        elif name in ('margin-bottom', 'margin-block-end'):
            bottom = remember('bottom', _classify_length(value))
        elif name == 'margin-block':
            top_kind, bottom_kind = _shorthand_vertical(value)
            top = remember('top', top_kind)
            bottom = remember('bottom', bottom_kind)
    if top in ('positive', 'other') or bottom in ('positive', 'other'):
        return 'gap'
    return 'none'


def ensure_margin_bottom(body, gap=PARAGRAPH_GAP):
    """Return (body, changed). Only writes the gap when there is no vertical margin."""
    if vertical_margin_state(body) == 'gap':
        return body, False
    replaced = False

    def _repl(match):
        nonlocal replaced
        replaced = True
        return match.group(1) + gap

    new_body, count = re.subn(
        r'(margin-bottom\s*:\s*)([^;]+)',
        _repl,
        body or '',
        count=1,
        flags=re.IGNORECASE)
    if count:
        return new_body, replaced
    stripped = (body or '').rstrip()
    if stripped and not stripped.endswith(';') and not stripped.endswith('{'):
        stripped += ';'
    spacer = '' if not stripped or stripped.endswith(('\n', ' ')) else ''
    return stripped + spacer + 'margin-bottom:' + gap, True


def selector_targets_paragraph(selector_text, p_classes, p_ids):
    if not selector_text:
        return False
    classes = p_classes or set()
    ids = p_ids or set()
    for part in selector_text.split(','):
        part = part.strip()
        if not part or part.startswith('|') or part.startswith('@'):
            continue
        compounds = re.split(r'\s*[>+~]\s*|\s+', part)
        subject = _PSEUDO_RE.sub('', compounds[-1] if compounds else '')
        match = re.match(
            r'^(?P<tag>\*|[a-zA-Z][\w-]*)?(?P<id>#[\w-]+)?(?P<cls>(?:\.[\w-]+)*)$',
            subject)
        if not match:
            continue
        tag = (match.group('tag') or '').lower()
        id_name = (match.group('id') or '')[1:]
        class_names = [
            item[1:] for item in re.findall(r'\.[\w-]+', match.group('cls') or '')]
        if tag == 'p':
            return True
        if tag in ('', '*'):
            if id_name and id_name in ids:
                return True
            if class_names and any(name in classes for name in class_names):
                return True
    return False


def _skip_comment_or_string(css, index):
    if css.startswith('/*', index):
        end = css.find('*/', index + 2)
        return len(css) if end < 0 else end + 2
    if index < len(css) and css[index] in ('"', "'"):
        quote = css[index]
        end = index + 1
        while end < len(css):
            if css[end] == '\\':
                end += 2
                continue
            if css[end] == quote:
                return end + 1
            end += 1
        return len(css)
    return None


def transform_css(css_text, p_classes, p_ids, gap=PARAGRAPH_GAP):
    """Rewrite paragraph rules in a stylesheet. Returns (css, saw_rule, changed)."""
    css = css_text or ''
    out = []
    saw = False
    changed = False
    index = 0
    length = len(css)

    def skip_block(start_brace):
        depth = 1
        cursor = start_brace + 1
        while cursor < length and depth:
            jumped = _skip_comment_or_string(css, cursor)
            if jumped is not None:
                cursor = jumped
                continue
            if css[cursor] == '{':
                depth += 1
            elif css[cursor] == '}':
                depth -= 1
            cursor += 1
        return cursor

    while index < length:
        jumped = _skip_comment_or_string(css, index)
        if jumped is not None:
            out.append(css[index:jumped])
            index = jumped
            continue
        if css[index] != '{':
            # Look ahead only when a block starts. Copy other characters.
            brace = css.find('{', index)
            if brace < 0:
                out.append(css[index:])
                break
            # Do not treat a brace inside a comment/string that starts before it.
            cursor = index
            found = None
            while cursor < length:
                jumped = _skip_comment_or_string(css, cursor)
                if jumped is not None:
                    cursor = jumped
                    continue
                if css[cursor] == '{':
                    found = cursor
                    break
                cursor += 1
            if found is None:
                out.append(css[index:])
                break
            prelude = css[index:found]
            prelude_stripped = prelude.strip()
            lower = prelude_stripped.lower()
            if lower.startswith('@') and not (
                    lower.startswith('@media') or lower.startswith('@supports')):
                end = skip_block(found)
                out.append(css[index:end])
                index = end
                continue
            if lower.startswith('@media') or lower.startswith('@supports'):
                out.append(css[index:found + 1])
                index = found + 1
                continue
            body_end = skip_block(found)
            body = css[found + 1:body_end - 1]
            if selector_targets_paragraph(prelude_stripped, p_classes, p_ids):
                saw = True
                new_body, body_changed = ensure_margin_bottom(body, gap)
                if body_changed:
                    changed = True
                    out.append(prelude + '{' + new_body + '}')
                else:
                    out.append(css[index:body_end])
            else:
                out.append(css[index:body_end])
            index = body_end
            continue
        out.append(css[index])
        index += 1
    return ''.join(out), saw, changed


def _patch_inline_paragraphs(html, gap=PARAGRAPH_GAP):
    changed = False

    def repl(match):
        nonlocal changed
        attrs = match.group(1) or ''
        style = _attr(attrs, 'style')
        if style is None or vertical_margin_state(style) == 'gap':
            return match.group(0)
        if not re.search(r'margin(?:-(?:top|bottom|block(?:-start|-end)?))?\s*:', style, re.IGNORECASE):
            return match.group(0)
        new_style, style_changed = ensure_margin_bottom(style, gap)
        if not style_changed:
            return match.group(0)
        changed = True
        new_attrs, count = re.subn(
            r'''style\s*=\s*(['"]).*?\1''',
            lambda item: 'style=' + item.group(1) + new_style + item.group(1),
            attrs,
            count=1,
            flags=re.IGNORECASE | re.DOTALL)
        if not count:
            return match.group(0)
        return '<p' + new_attrs + '>'

    return _P_OPEN_RE.sub(repl, html), changed


def update_html_paragraph_gap(html, p_classes, p_ids, gap=PARAGRAPH_GAP):
    """Update <style> blocks and explicit zero margins on <p>. Returns (html, saw, changed)."""
    saw = False
    changed = False

    def style_repl(match):
        nonlocal saw, changed
        new_css, block_saw, block_changed = transform_css(
            match.group(2), p_classes, p_ids, gap)
        if block_saw:
            saw = True
        if not block_changed:
            return match.group(0)
        changed = True
        return match.group(1) + new_css + match.group(3)

    html = _STYLE_BLOCK_RE.sub(style_repl, html or '')
    html, inline_changed = _patch_inline_paragraphs(html, gap)
    if inline_changed:
        changed = True
    return html, saw, changed


def _inject_gap_style(html):
    if PARAGRAPH_GAP_STYLE_ID in (html or ''):
        return html, False
    if not _P_OPEN_RE.search(html or ''):
        return html, False
    block = (
        '<style id="%s" type="text/css">p{margin-bottom:%s}</style>'
        % (PARAGRAPH_GAP_STYLE_ID, PARAGRAPH_GAP))
    lower = html.lower()
    head = lower.rfind('</head>')
    if head >= 0:
        return html[:head] + block + html[head:], True
    body = lower.find('<body')
    if body >= 0:
        end = html.find('>', body)
        if end >= 0:
            return html[:end + 1] + block + html[end + 1:], True
    return block + html, True


def ensure_paragraph_gap(container, changed_files):
    """Add 0.8em below paragraphs that do not already have vertical spacing."""
    from calibre.ebooks.oeb.polish.container import OEB_DOCS, OEB_STYLES

    html_names = [name for name, mt in container.mime_map.items() if mt in OEB_DOCS]
    style_names = [name for name, mt in container.mime_map.items() if mt in OEB_STYLES]
    p_classes = set()
    p_ids = set()
    html_has_p = {}
    for name in html_names:
        data = container.raw_data(name)
        classes, ids, found = collect_paragraph_marks(data)
        p_classes.update(classes)
        p_ids.update(ids)
        html_has_p[name] = found

    saw_rule = False
    touched = False
    for name in style_names:
        sheet = container.parsed(name)
        sheet_changed = False
        for rule in _iter_style_rules(sheet):
            selector = getattr(rule, 'selectorText', '') or ''
            if not selector_targets_paragraph(selector, p_classes, p_ids):
                continue
            saw_rule = True
            body = rule.style.cssText or ''
            if isinstance(body, bytes):
                body = body.decode('utf-8')
            new_body, body_changed = ensure_margin_bottom(body)
            if not body_changed:
                continue
            rule.style.cssText = new_body
            sheet_changed = True
        if not sheet_changed:
            continue
        container.dirty(name)
        if name not in changed_files:
            changed_files.append(name)
        touched = True

    for name in html_names:
        data = container.raw_data(name)
        new_data, block_saw, block_changed = update_html_paragraph_gap(
            data, p_classes, p_ids)
        if block_saw:
            saw_rule = True
        if not block_changed or new_data == data:
            continue
        container.dirty(name)
        container.open(name, 'w').write(new_data)
        if name not in changed_files:
            changed_files.append(name)
        touched = True

    if saw_rule:
        return touched

    injected = False
    for name in html_names:
        if not html_has_p.get(name):
            continue
        data = container.raw_data(name)
        new_data, did = _inject_gap_style(data)
        if not did:
            continue
        container.dirty(name)
        container.open(name, 'w').write(new_data)
        if name not in changed_files:
            changed_files.append(name)
        injected = True
    return injected or touched


def _iter_style_rules(parent):
    for rule in parent:
        rule_type = getattr(rule, 'type', None)
        if rule_type == getattr(rule, 'STYLE_RULE', None):
            yield rule
            continue
        if rule_type in (
                getattr(rule, 'MEDIA_RULE', None),
                getattr(rule, 'SUPPORTS_RULE', None)):
            for child in _iter_style_rules(rule):
                yield child
