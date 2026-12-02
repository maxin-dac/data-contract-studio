"""Data Contract Studio - app-specific i18n helpers.

Plain translations live in i18n/fr.json + i18n/en.json and are served by
i18n.catalog (suite-shared loader - byte-identical across the four apps of
the Data Suite). This module keeps the app-specific warning formatter.
"""
from __future__ import annotations

from i18n.catalog import t  # noqa: F401  (re-exported)


def format_warning(warning: str, lang: str = "en") -> str:
    key = f"warn_{warning}"
    translated = t(key, lang)
    if translated != key:
        return translated
    return str(warning)
