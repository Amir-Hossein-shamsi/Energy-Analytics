from django.apps import AppConfig
from django.conf import settings
import mongoengine

class DevicesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'devices'
    def ready(self):
        # Always connect when the app is ready
        mongoengine.connect(
            db=settings.MONGO_DB_NAME,
            host=settings.MONGO_HOST,
            port=settings.MONGO_PORT,
            username=settings.MONGO_USERNAME,
            password=settings.MONGO_PASSWORD,
            alias="default",  # important: sets the default connection
        )
