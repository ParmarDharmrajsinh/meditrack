from django.urls import path
from . import views

app_name = 'adminapp'

urlpatterns = [
    path('login/', views.admin_login, name='login'),
    path('dashboard/', views.admin_dashboard, name='dashboard'),
    path('logout/', views.admin_logout, name='logout'),

    path('low_stock/', views.low_stock, name='low_stock'),
    path('restock/<int:medicine_id>/', views.restock, name='restock'),

    path('ratings/', views.ratings, name='ratings'),

    path('reminder/', views.reminder_page, name='reminder'),
    path('scheduled_orders/', views.scheduled_orders, name='scheduled_orders'),
    path('shop_analytics/', views.shop_analytics, name='shop_analytics'),
]