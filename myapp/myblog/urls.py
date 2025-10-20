from django.urls import path
from . import views


app_name = 'myblog'


urlpatterns = [
    path('', views.home, name= 'home'),
    path('post/<int:pk>/', views.post_detail_view, name='post_detail'),
]