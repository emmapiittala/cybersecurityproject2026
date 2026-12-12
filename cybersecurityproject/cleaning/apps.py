from django.apps import AppConfig


class CleaningConfig(AppConfig):
    name = 'cleaning'

## A09 Security Logging and Monitoring Failures Fixed, to test fixed version, uncomment this.
##    def ready(self):
##        from . import signals