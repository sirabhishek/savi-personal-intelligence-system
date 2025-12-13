from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

# For a simple login/signup page, Django's built-in User model is often sufficient.
# You can use it directly without defining a custom model here.
#
# If you need to add custom fields (e.g., 'date_of_birth', 'profile_picture', etc.)
# to your user, you would extend Django's AbstractUser model.
#
#
class CustomUser(AbstractUser):
    phone_number = models.CharField(max_length=15, unique=True)
    date_of_birth = models.DateField(null=True, blank=True)
    sex = models.CharField(max_length=10, choices=[('male', 'Male'), ('female', 'Female')], null=True, blank=True)
    occupation = models.CharField(max_length=100, null=True, blank=True)
    country = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return self.username

# If you create a CustomUser model, remember to update AUTH_USER_MODEL in hello_world/settings.py
# AUTH_USER_MODEL = 'app.CustomUser'
