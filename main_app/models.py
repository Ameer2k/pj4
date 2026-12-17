from django.db import models
from django.core.validators import MaxValueValidator, MinValueValidator
from django.contrib.auth import get_user_model


class Category(models.Model):
    name = models.CharField(max_length=80)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'categories'
        verbose_name_plural = 'Categories'
        ordering = ['name']


class Recipe(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    ingredients = models.TextField(help_text='One ingredient per line')
    instructions = models.TextField()
    prep_time = models.PositiveIntegerField(help_text='In minutes', validators=[
        MinValueValidator(1),
        MaxValueValidator(1440)
    ])
    servings = models.PositiveIntegerField(default=1, validators=[
        MinValueValidator(1),
        MaxValueValidator(100)
    ])
    image_url = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # ForeignKey(): 1 to many relationships
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='recipes')
    created_by = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='recipes_created')

    def __str__(self):
        return self.title

    class Meta:
        db_table = 'recipes'
        ordering = ['-created_at']


class Review(models.Model):
    rating = models.PositiveIntegerField(validators=[
        MinValueValidator(1),
        MaxValueValidator(5)
    ])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(get_user_model(), on_delete=models.CASCADE, related_name='reviews_written')

    def __str__(self):
        return f'{self.recipe.title} - {self.rating}/5'

    class Meta:
        db_table = 'reviews'
        ordering = ['-created_at']