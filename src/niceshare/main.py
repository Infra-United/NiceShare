"""Main Entrypoint for the programm that starts up the UI and retrieves needet files."""
import asyncio
import locale
import os
from pathlib import Path

import jwt
from dotenv import dotenv_values, load_dotenv
from nicegui import app, ui

from niceshare.cli import ARGS
from niceshare.helper.config import settings
from niceshare.helper.env import create_default_env
from niceshare.helper.logger import LOGGER
from niceshare.helper.paths import SubDirs, get_path
from niceshare.io.load_data import load_data_from_dav, load_wiki_from_dav
from niceshare.ui.root import root


def main():
    """Main Function. Retrieves Data and starts the UI.

    Creates base files if they are missing or nextcloud is disabled.
    """
    env_file = get_path(".env", SubDirs.CONFIG)
    LOGGER.debug(f"Found .env_file @ {env_file}") if env_file.exists() else create_default_env(env_file)

    if ARGS.no_nextcloud:
        # Creating default files if they do not exist
        for md in ["help", "warehouse", "start"]:
            if not Path("/files/pages/" + getattr(settings,md)["path"]).exists():
                LOGGER.info(f"Creating starting file {md}.md in files/pages/")
                with Path.open(f"./files/pages/{getattr(settings,md)["path"]}", 'w') as file:
                    file.write(f"{md}.md File \n Enter Information for the {md} here")
        if not Path("/files/pages/" + settings.form["terms"]["path"]).exists():
            LOGGER.info("Creating starting file form terms.md in files/pages")
            with Path.open(f"./files/pages/{settings.form["terms"]["path"]}", 'w') as file:
                file.write(f"{md}.md File \n Enter Information for the form terms here")

    # Attempt to fetch Data from nextcloud, then load them locally 
    warehouses, pages = asyncio.run(load_data_from_dav())
    
    # Load wiki if enabled
    wiki =  asyncio.run(load_wiki_from_dav()) if settings.help["wiki"] else None

    load_dotenv()
    LOGGER.debug(dotenv_values())

    if len(os.environ["UI_AUTH_SECRET"]) < 32:
        raise jwt.exceptions.InvalidKeyError("Auth Secret must be at least 32 characters long")
    
    locale.setlocale(locale.LC_TIME, settings.locale)
    storage_secret = os.environ["UI_STORAGE_SECRET"]
    os.environ.setdefault("NICEGUI_STORAGE_PATH", str(get_path(SubDirs.USERS)))

    app.add_static_file(local_file=get_path("manifest.json", SubDirs.PWA), url_path="/helpers/manifest.json", strict=False)
    app.add_static_file(local_file=get_path("service_worker.js", SubDirs.PWA), url_path="/helpers/service_worker.js", strict=False)
    app.add_static_file(local_file=get_path("favicon.png", SubDirs.DATA), url_path="/favicon.ico", strict=False)

    Path("./pwa/splash/").mkdir(exist_ok=True,parents=True)
    Path("./pwa/icons/").mkdir(exist_ok=True,parents=True)
    app.add_static_files("/splash/", get_path("splash", SubDirs.PWA))
    app.add_static_files("/icons/", get_path("icons", SubDirs.PWA))
    ui.run(
        root=lambda: root(warehouses, pages, wiki),
        language=settings.language,
        uvicorn_logging_level="debug" if ARGS.debug else "info",
        show=False,
        reload=ARGS.reload,
        uvicorn_reload_dirs=str(get_path("").parent.joinpath("src")),
        title=settings.title,
        favicon=get_path(settings.favicon),
        port=settings.port,
        uvicorn_reload_excludes=str(get_path("")),
        storage_secret=storage_secret if storage_secret else "12341232312",
    )
    LOGGER.debug("Successfully started UI.")


if __name__ in {"__main__", "__mp_main__"}:
    main()
