"""Path Enforcment module."""
from enum import StrEnum, auto
from pathlib import Path

import niceshare


class SubDirs(StrEnum):
    """All Subdirectories used and created by this application."""
    CONFIG = auto()
    DATA = auto()
    PWA = auto()
    USERS = auto()
    IMAGES = auto()
    LOCALES = auto()
    LISTS = auto()
    PAGES = auto()

def ensure_directory_structure(warehouse_names: list[str]) -> None:
    """Creates any missing directories.

    Args:
        warehouse_names (list[str]): List of all warehouse names 
    
    """
    for subdir in SubDirs:
        subdir = get_path(subdir)
        if not subdir.exists():
            Path.mkdir(subdir)
        if subdir == SubDirs.IMAGES:
            for warehouse in warehouse_names:
                warehouse_dir = get_path(warehouse, SubDirs.IMAGES)
                if not warehouse_dir.is_dir():
                    Path.mkdir(warehouse_dir)


def get_path(filename: str, subdir: SubDirs | None = None) -> Path:
    """Returns a full filepath based on the name (with suffix) and a subdirectory (or none) to search in.

    Args:
        filename (str): The name of the file to return the path from
        subdir (Literal["users", "images", "locales", "lists", "pages"]): Literal options for subfolders to search in

    Returns:
        Path: The requested path 
    
    """
    if subdir is not None:
        return Path(niceshare.__file__).parent.parent.parent.joinpath(f"{subdir}/{filename}")
    else:
        return Path(niceshare.__file__).parent.parent.parent.joinpath(f"{filename}")