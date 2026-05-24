from django.urls import path
from . import views

urlpatterns = [
    path('', views.application_list, name='application_list'),
    path('add/', views.add_application, name='add_application'),
    path('update/<int:id>/', views.update_application, name='update_application'),
    path('delete/<int:id>/', views.delete_application, name='delete_application'),
    path('view/<int:id>/', views.application_detail, name='application_detail'),
]