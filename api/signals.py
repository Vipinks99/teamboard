import secrets

from django.contrib.auth.models import User
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver

from .models import Company


@receiver(pre_save, sender=User)
def flag_first_save(sender, instance, **kwargs):
    # Django resets _state.adding to False before post_save fires,
    # so it has to be read here and carried over.
    instance._is_first_save = instance._state.adding


@receiver(post_save, sender=User)
def create_company_profile(sender, instance, **kwargs):
    if instance._is_first_save:
        Company.objects.create(
            user=instance,
            company_name=instance.email,  # overwritten by the register view
            api_key=secrets.token_urlsafe(32),
        )
