# -*- coding: utf-8 -*-

'''User-facing reminder dialogs without a copy-to-clipboard button.'''

from calibre.gui2 import error_dialog, info_dialog, question_dialog


def _call_dialog(func, *args, **kwargs):
    '''Call a Calibre dialog, dropping copy-button control on older builds.'''
    try:
        return func(*args, **kwargs)
    except TypeError:
        kwargs.pop('show_copy_button', None)
        return func(*args, **kwargs)


def show_notice(parent, title, message, det_msg='', show=True):
    '''Show an information reminder. Copy is omitted because there is nothing to keep.'''
    return _call_dialog(
        info_dialog, parent, title, message, det_msg=det_msg, show=show,
        show_copy_button=False)


def show_problem(parent, title, message, det_msg='', show=True):
    '''Show a problem reminder. Copy stays available only when details are present.'''
    return _call_dialog(
        error_dialog, parent, title, message, det_msg=det_msg, show=show,
        show_copy_button=bool(det_msg))


def ask_confirm(parent, title, message, det_msg='', default_yes=True,
                yes_text=None, no_text=None, **kwargs):
    '''Ask a yes/no question without a copy-to-clipboard button.'''
    kwargs['show_copy_button'] = False
    return _call_dialog(
        question_dialog, parent, title, message, det_msg=det_msg,
        default_yes=default_yes, yes_text=yes_text, no_text=no_text, **kwargs)
