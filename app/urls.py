from django.urls import path
from app import views

urlpatterns = [
    path('', views.home, name='home'),
    path('normallist/', views.normallist, name='normallist'),
    path('normalpost/', views.normalpost, name='normalpost'),
    path('post/<int:post_id>/', views.post_detail, name='post_detail'),
]
