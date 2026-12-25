from django.db import models


class Comfort(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Qulaylik nomi")
    icon = models.CharField(max_length=100, blank=True, verbose_name="Ikonka nomi")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Qulaylik"
        verbose_name_plural = "Qulayliklar"


class HomeComfort(models.Model):
    home = models.ForeignKey(
        "home.Home", on_delete=models.CASCADE, related_name="home_comfort"
    )

    comfort = models.ForeignKey(
        Comfort, on_delete=models.PROTECT, related_name="home"
    )

    def __str__(self):
        return f"{self.mulk.title} - {self.qulaylik.name}"

    class Meta:
        verbose_name = "Mulk qulayligi"
        verbose_name_plural = "Mulk qulayliklari"
