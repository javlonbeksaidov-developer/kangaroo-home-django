from django.conf import settings
from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    avatar = models.ImageField(
        upload_to="profile_images/", blank=True, verbose_name="Profil rasmi"
    )
    birth_date = models.DateField(null=True, blank=True, verbose_name="Tug'ilgan kun")
    phone_number = models.CharField(
        max_length=20, blank=True, verbose_name="Telefon raqam"
    )

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )

    def __str__(self):
        return f"{self.user.username} profili"

    class Meta:
        verbose_name = "Foydalanuvchi"
        verbose_name_plural = "Foydalanuvchilar"


class TelegramProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="telegram_profile",
    )

    telegram_id = models.BigIntegerField(unique=True, verbose_name="Telegram ID")
    telegram_username = models.CharField(
        max_length=150, blank=True, null=True, verbose_name="Telegram Username"
    )
    telegram_first_name = models.CharField(
        max_length=150, blank=True, null=True, verbose_name="Telegram Ismi"
    )
    telegram_last_name = models.CharField(
        max_length=150, blank=True, null=True, verbose_name="Telegram Familiyasi"
    )

    joined_at = models.DateTimeField(auto_now_add=True)
    last_active = models.DateTimeField(auto_now=True)

    def __str__(self):
        return str(
            f"{self.telegram_first_name or 'Foydalanuvchi'} - {self.telegram_id}"
        )

    class Meta:
        verbose_name = "Telegram Foydalanuvchi"
        verbose_name_plural = "Telegram Foydalanuvchilar"
