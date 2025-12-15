from django.urls import path
from . import views

app_name = 'penal'

urlpatterns = [
    path('login/', views.admin_login, name='login'),
    path('logout/', views.admin_logout, name='logout'),

    path('dashboard/', views.admin_dashboard, name='dashboard'),
    path('low-stock/', views.low_stock, name='low_stock'),
    path('ratings/', views.ratings, name='ratings'),
    path('schedule/', views.schedule, name='schedule'),
    path('reminder/', views.reminder, name='reminder'),
    path('shops/', views.shops, name='shops'),
]
