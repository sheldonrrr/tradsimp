# -*- coding: utf-8 -*-

import os
import sys
import unittest
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from resources.footnote_markers import mark_image_only_footnote_links

EPUB_TYPE = '{http://www.idpf.org/2007/ops}type'
IMAGE_NAMES = {'Images/note.png'}


def _resolve(href):
    if (href or '').endswith('note.png'):
        return 'Images/note.png'
    return None


def _paragraph(href, note_attrs, text=None, src='../Images/note.png'):
    p = ET.Element('p')
    p.text = '正文'
    a = ET.SubElement(p, 'a', dict(note_attrs))
    a.set('href', href)
    if text is not None:
        a.text = text
    ET.SubElement(a, 'img', {'alt': '', 'src': src})
    a.tail = '。'
    return p, a


class FootnoteMarkerTests(unittest.TestCase):
    def test_duokan_image_only_noteref_uses_the_note_number(self):
        p, a = _paragraph('#note1', {
            'class': 'duokan-footnote',
            'id': 'ref1',
            EPUB_TYPE: 'noteref',
        })
        self.assertTrue(mark_image_only_footnote_links(p, IMAGE_NAMES, _resolve))
        self.assertEqual(a.text, '1')
        self.assertEqual(a.get('href'), '#note1')
        self.assertEqual(a.get('id'), 'ref1')
        for child in list(a):
            a.remove(child)
        self.assertEqual(a.text, '1')
        self.assertEqual(list(a), [])

    def test_last_number_in_the_fragment_is_the_marker(self):
        p, a = _paragraph('#duokan-footnote-12', {'class': 'duokan-footnote'})
        self.assertTrue(mark_image_only_footnote_links(p, IMAGE_NAMES, _resolve))
        self.assertEqual(a.text, '12')

    def test_fragment_without_a_number_uses_zhu(self):
        p, a = _paragraph('#note', {'class': 'footnote'})
        self.assertTrue(mark_image_only_footnote_links(p, IMAGE_NAMES, _resolve))
        self.assertEqual(a.text, '注')

    def test_literal_epub_type_is_a_note_reference(self):
        p, a = _paragraph('#note3', {'epub:type': 'noteref'})
        self.assertTrue(mark_image_only_footnote_links(p, IMAGE_NAMES, _resolve))
        self.assertEqual(a.text, '3')

    def test_link_that_already_has_text_is_unchanged(self):
        p, a = _paragraph('#note1', {'class': 'duokan-footnote'}, text='见')
        self.assertFalse(mark_image_only_footnote_links(p, IMAGE_NAMES, _resolve))
        self.assertEqual(a.text, '见')

    def test_ordinary_image_link_is_unchanged(self):
        p, a = _paragraph('#fig1', {})
        self.assertFalse(mark_image_only_footnote_links(p, IMAGE_NAMES, _resolve))
        self.assertIsNone(a.text)

    def test_already_empty_note_link_is_not_filled(self):
        p = ET.Element('p')
        a = ET.SubElement(p, 'a', {
            'class': 'duokan-footnote',
            'href': '#note1',
        })
        self.assertFalse(mark_image_only_footnote_links(p, IMAGE_NAMES, _resolve))
        self.assertIsNone(a.text)

    def test_image_that_is_not_being_removed_is_left_alone(self):
        p, a = _paragraph('#note1', {'class': 'duokan-footnote'}, src='../Images/keep.png')
        self.assertFalse(mark_image_only_footnote_links(p, IMAGE_NAMES, _resolve))
        self.assertIsNone(a.text)


if __name__ == '__main__':
    unittest.main()
