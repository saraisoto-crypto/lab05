from django.db import models


class Movie(models.Model):
    title = models.CharField(max_length=200)
    synopsis = models.TextField()
    release_date = models.DateField(null=True, blank=True)
    duration_minutes = models.PositiveIntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Película'
        verbose_name_plural = 'Películas'

    def __str__(self):
        return self.title