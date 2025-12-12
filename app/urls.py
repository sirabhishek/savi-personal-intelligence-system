from django.urls import path
from . import views # Import views from the current app

urlpatterns = [
    path('', views.hello_world, name='hello_world'), # Map root URL of this app to our view
]