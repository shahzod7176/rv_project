from django.utils import timezone

from django.db import models


class Table(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    datetime_at = models.DateTimeField(default=timezone.now)
    url = models.URLField(max_length=500, blank=True, null=True)
    image = models.ImageField(upload_to="images/", blank=True, null=True)
    views = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = 'table'
        verbose_name = 'Table'
        verbose_name_plural = 'Tables'

    def __str__(self):
        return self.name
