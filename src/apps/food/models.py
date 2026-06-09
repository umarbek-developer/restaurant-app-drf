from django.db import models
# Create your models here.


class Category(models.Model):
    name_uz = models.CharField(max_length=255)
    name_ru = models.CharField(max_length=255)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name_uz}"



class Food(models.Model):
  category = models.ForeignKey(Category, on_delete=models.CASCADE)
  name_uz = models.CharField(max_length=255)
  name_ru = models.CharField(max_length=255)
  price = models.PositiveIntegerField()
  desc_uz = models.TextField()
  desc_ru = models.TextField()
  image = models.ImageField(upload_to='foods/', blank=True, null=True)
  is_active = models.BooleanField(default=True)
  is_spicy = models.BooleanField(default=False)
  calories = models.PositiveIntegerField()

  def __str__(self):
     return f"{self.name_uz}"
