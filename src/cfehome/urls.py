from django.contrib import admin
from django.urls import path
import cfehome.views

urlpatterns = [
    path('', cfehome.views.homepage, name='homepage'),
    path('admin/', admin.site.urls),
]