from django.db import models

class pageVisit(models.Model):
    url = models.TextField(blank=True, null=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.url} visited at {self.timestamp}"
