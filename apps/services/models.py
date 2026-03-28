from django.db import models

# Create your models here.
class ProcessMenu(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ["order"]


class ProcessDetail(models.Model):
    menu = models.ForeignKey(
        ProcessMenu,
        on_delete=models.CASCADE,
        related_name="details"
    )

    heading = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to="process/")

    def __str__(self):
        return self.heading


class ProcessPoint(models.Model):
    detail = models.ForeignKey(
        ProcessDetail,
        on_delete=models.CASCADE,
        related_name="points"
    )

    text = models.CharField(max_length=255)

    def __str__(self):
        return self.text
    
class ServiceLocation(models.Model):

    city = models.CharField(max_length=100)
    project_name = models.CharField(max_length=200, blank=True)

    latitude = models.FloatField()
    longitude = models.FloatField()

    description = models.TextField(blank=True)

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.city