# -*- coding: utf-8 -*-

import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from resources.body_class import append_calibre_chinese_text_class


class BodyClassTests(unittest.TestCase):
    def test_id_stays_outside_the_class_value(self):
        tag = '<body class="main" id="ch01">'
        attrs = [('class', 'main'), ('id', 'ch01')]
        self.assertEqual(
            append_calibre_chinese_text_class(tag, attrs),
            '<body class="main calibre-chinese_text" id="ch01">')

    def test_single_quotes_are_kept(self):
        tag = """<body class='main' id="ch01">"""
        attrs = [('class', 'main'), ('id', 'ch01')]
        self.assertEqual(
            append_calibre_chinese_text_class(tag, attrs),
            """<body class='main calibre-chinese_text' id="ch01">""")

    def test_data_class_is_not_the_class_attribute(self):
        tag = '<body data-class="x" class="main" id="ch01">'
        attrs = [('data-class', 'x'), ('class', 'main'), ('id', 'ch01')]
        self.assertEqual(
            append_calibre_chinese_text_class(tag, attrs),
            '<body data-class="x" class="main calibre-chinese_text" id="ch01">')

    def test_token_already_present_is_unchanged(self):
        tag = '<body class="main calibre-chinese_text" id="ch01">'
        attrs = [('class', 'main calibre-chinese_text'), ('id', 'ch01')]
        self.assertEqual(append_calibre_chinese_text_class(tag, attrs), tag)

    def test_token_inside_another_attribute_still_adds_the_class(self):
        tag = '<body class="main" id="calibre-chinese_text">'
        attrs = [('class', 'main'), ('id', 'calibre-chinese_text')]
        self.assertEqual(
            append_calibre_chinese_text_class(tag, attrs),
            '<body class="main calibre-chinese_text" id="calibre-chinese_text">')

    def test_missing_class_is_inserted_on_the_tag_name(self):
        tag = '<body id="ch01">'
        attrs = [('id', 'ch01')]
        self.assertEqual(
            append_calibre_chinese_text_class(tag, attrs),
            '<body class="calibre-chinese_text" id="ch01">')

    def test_uppercase_body_keeps_its_tag_case(self):
        tag = '<BODY id="ch01">'
        attrs = [('id', 'ch01')]
        self.assertEqual(
            append_calibre_chinese_text_class(tag, attrs),
            '<BODY class="calibre-chinese_text" id="ch01">')


if __name__ == '__main__':
    unittest.main()
