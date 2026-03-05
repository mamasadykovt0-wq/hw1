from django.db import models

class Settings(models.Model):
    title = models.CharField(
        max_length=155,
        verbose_name="Заголовок"
    )

    description = models.TextField(
        verbose_name="Описание"
    )

    key = models.SlugField(
        unique=True,
        verbose_name="Ключ"
    )

    is_public = models.BooleanField(
        default=True,
        verbose_name="Публичная"
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Обновлено"
    )

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["key"]
        verbose_name = "Настройка"
        verbose_name_plural = "Настройки"