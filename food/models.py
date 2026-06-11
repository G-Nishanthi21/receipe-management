from django.db import models


# Category Model
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField()
    created_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# Recipe Model
class Recipe(models.Model):

    LEVEL = [
        ('Easy', 'Easy'),
        ('Medium', 'Medium'),
        ('Hard', 'Hard')
    ]

    title = models.CharField(max_length=200)
    ingredients = models.TextField()
    steps = models.TextField()
    prep_time = models.IntegerField()
    cook_time = models.IntegerField()
    difficulty = models.CharField(
        max_length=20,
        choices=LEVEL
    )

    created_on = models.DateTimeField(auto_now_add=True)

    image = models.ImageField(
        upload_to="recipe_images/",
        null=True,
        blank=True
    )

    recipe_file = models.FileField(
        upload_to="recipe_files/",
        null=True,
        blank=True
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return self.title


# Chef Model
class Chef(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=15)

    experience = models.IntegerField()

    profile_photo = models.ImageField(
        upload_to="chef_photos/"
    )

    def __str__(self):
        return self.name


# ChefRecipe Model
class ChefRecipe(models.Model):

    chef = models.ForeignKey(
        Chef,
        on_delete=models.CASCADE
    )

    recipe = models.ForeignKey(
        Recipe,
        on_delete=models.CASCADE
    )

    created_date = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.chef.name}-{self.recipe.title}"
   