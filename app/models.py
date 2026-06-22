from django.db import models
from django.contrib.auth.models import User


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Post(models.Model):
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='posts'
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='posts'
    )

    title = models.CharField(max_length=200)

    description = models.TextField()

    content = models.TextField(blank=True)

    author_name = models.CharField(max_length=200, blank=True)

    role = models.CharField(max_length=200, blank=True)

    email = models.EmailField(blank=True)

    tags = models.CharField(max_length=500, blank=True)

    price = models.CharField(max_length=100, blank=True)

    duration = models.CharField(max_length=100, blank=True)

    website = models.URLField(blank=True)

    level = models.CharField(max_length=100, blank=True)

    language = models.CharField(max_length=100, blank=True)

    institute = models.CharField(max_length=200, blank=True)

    certificate = models.CharField(max_length=200, blank=True)

    author_bio = models.TextField(blank=True)

    meta_desc = models.CharField(max_length=160, blank=True)

    image = models.ImageField(
        upload_to='posts/',
        blank=True,
        null=True
    )

    is_published = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title