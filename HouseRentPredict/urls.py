from django.contrib import admin
from django.urls import path
from . import views
# path(url, view_func, url_name)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('home', views.home, name="HomePage"),
    path('about', views.about, name="AboutPage"),
    path('contact', views.contact, name="ContactPage"),
    path('', views.base, name="Base")
]
