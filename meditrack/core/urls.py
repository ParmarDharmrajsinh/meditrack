from django.urls import path
from . import views

urlpatterns = [

    # Home
    path('', views.home, name='home'),

    # Auth
    path('login/', views.login_user, name='login'),
    path('register/', views.register_user, name='register'),
    path('logout/', views.logout_user, name='logout'),

    # Medicines
    path('medicines/', views.medicines, name='medicines'),
    path('add_medicine/', views.add_medicine, name='add_medicine'),
    path('edit_medicine/<int:mid>/', views.edit_medicine, name='edit_medicine'),
    path('delete_medicine/<int:mid>/', views.delete_medicine, name='delete_medicine'),

    # Stores
    path('stores/', views.stores, name='stores'),
    path('add_store/', views.add_store, name='add_store'),
    path('edit_store/<int:sid>/', views.edit_store, name='edit_store'),
    path('delete_store/<int:sid>/', views.delete_store, name='delete_store'),
    path('home/', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('concat/', views.concat, name='concat'),
]
