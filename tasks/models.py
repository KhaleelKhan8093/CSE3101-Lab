from django.db import models


class Todo(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Newest first; the id breaks ties so the order is always stable.
        ordering = ["-created_at", "-id"]

    def __str__(self):
        return self.title
