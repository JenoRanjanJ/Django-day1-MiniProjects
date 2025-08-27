from django.db import models

# Create your models here.
class Project(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    link = models.URLField(blank=True)
    tags = models.CharField(max_length=200, blank=True)
    featured = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Skill(models.Model):
    name = models.CharField(max_length=80)
    level = models.IntegerField(default=1)
    is_primary = models.BooleanField(default=False)

    def __str__(self):
        return self.name