## A09 Security Logging and Monitoring Failures Fixed, to test fixed version, uncomment this.
##from django.dispatch import receiver
##from django.contrib.auth.signals import user_login_failed
##import logging


##logger = logging.getLogger(__name__)

##@receiver(user_login_failed)
##def my_receiver(sender, **kwargs):
##    credentials = kwargs.get("credentials")
##    username = credentials.get("username")
##    logger.warning("Failed login: " + username)
    
    