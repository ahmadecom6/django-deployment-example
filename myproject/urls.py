# myproject/urls.py

from django.contrib import admin
from django.urls import path, include
from five import views

urlpatterns = [
    path('', views.index, name='index'),
    path('admin/', admin.site.urls),
    path('five/', include('five.urls')),
    path('logout/', views.user_logout, name='user_logout'),
    path('special/', views.special, name='special'),
]