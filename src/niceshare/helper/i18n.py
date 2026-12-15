"""Module for internationalization (translation)."""

from i18n_modern import I18nModern

from niceshare.helper.config import settings
from niceshare.helper.paths import SubDirs, get_path

i18n = I18nModern(settings.language, str(get_path(f"{settings.language}.yml", SubDirs.LOCALES)))
