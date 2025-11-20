from django.urls import path
from school_app import views

urlpatterns = [
    path('', views.home, name='home'),
    path('result/<str:name>/', views.show_result, name='show-result'),
]
