from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name


class FoodSpot(models.Model):
    PRICE_CHOICES = [
        ('$', '$ (Budget)'),
        ('$$', '$$ (Moderate)'),
        ('$$$', '$$$ (Expensive)'),
    ]

    name = models.CharField(max_length=100)
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name='spots'
    )
    description = models.TextField()
    price_range = models.CharField(
        max_length=3, choices=PRICE_CHOICES, default='$'
    )
    location = models.CharField(max_length=150)
    is_open = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class DailySpecial(models.Model):
    spot = models.ForeignKey(
        FoodSpot, on_delete=models.CASCADE, related_name='specials'
    )
    title = models.CharField(max_length=100)
    day = models.CharField(max_length=20)  
    price = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return f'{self.title} - {self.spot.name}'