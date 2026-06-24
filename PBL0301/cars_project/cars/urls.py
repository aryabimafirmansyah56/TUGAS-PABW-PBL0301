from django.urls import path
from . import views

urlpatterns = [
    path('', views.readcar, name='index'),
    path('createcar/', views.createcar, name='createcar'),
    path('readcar/', views.readcar, name='readcar'),
    path('updatecar/<int:car_id>/', views.updatecar_form, name='updatecar_form'),
    path('updatecarsave/', views.updatecarsave, name='updatecarsave'),
    path('deletecar/<int:car_id>/', views.deletecar_form, name='deletecar_form'),
    path('deletecarsave/', views.deletecarsave, name='deletecarsave'),
    path('searchcar/', views.searchcar, name='searchcar'),
]