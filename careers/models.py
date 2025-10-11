from django.db import models


class CareerPost(models.Model):
    username = models.CharField(
        max_length=255,
        null=False,
        blank=False,
    )
    title = models.CharField(
        max_length=255,
        null=False,
        blank=False,
    )
    content = models.TextField(
        null=False,
        blank=False,
    )
    created_time = models.DateField(
        auto_now_add=True,
        null=False,
        blank=False,
    )
