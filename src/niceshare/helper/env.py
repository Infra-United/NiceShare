""".env file settings."""
from pathlib import Path

from niceshare.helper.logger import LOGGER


def create_default_env(path: Path):
    """Creates a default .env File."""
    LOGGER.warning("Creating default .env file")
    with Path.open(path, "w") as file:
        file.write(
            """
                #.env
                # Nextcloud
                NEXTCLOUD_TOKEN=my-super-secret-nextcloud-app-token
                NEXTCLOUD_USER=exampleuser
                NEXTCLOUD_DOMAIN=cloud.example.org

                # UI
                UI_STORAGE_SECRET=somerandomstringlongenoughtobesafe
                UI_ADMIN_PASSWORD="some password you will use to log in to admin panel"
                UI_AUTH_SECRET=somerandomstringlongerthan32characters

                # Mail
                MAIL_USER=user@example.org
                MAIL_PORT=465
                MAIL_PASSWORD="my super secret mail password"
                MAIL_DOMAIN=mailserver.example.org
            """
        )
