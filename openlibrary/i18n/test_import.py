"""Importing the i18n package has to work before anything else can.

``openlibrary/conftest.py`` imports ``openlibrary.i18n``, so a module in this package that does
not compile takes the whole test suite down with a SyntaxError and no test name attached to it.
These tests import the package and its validators directly, so the failure names the module.
"""

import importlib


def test_the_i18n_package_imports():
    i18n = importlib.import_module("openlibrary.i18n")
    assert callable(i18n.gettext)
    assert callable(i18n.ungettext)


def test_the_validators_import_and_are_wired_into_the_package():
    validators = importlib.import_module("openlibrary.i18n.validators")
    assert callable(validators.validate)
    assert callable(validators.check_source_string)
    assert callable(validators.render_errors)
