from django.urls import path
from django.views.generic import RedirectView
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path(
        'dashboard/admin/',
        RedirectView.as_view(pattern_name='admin:index', permanent=False),
        name='dashboard-admin-redirect',
    ),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('users/', views.users_management, name='users-management'),
    path('users/add/', views.add_user, name='add-user'),
    path('users/<int:user_id>/edit/', views.edit_user, name='edit-user'),
    path('users/<int:user_id>/delete/', views.delete_user, name='delete-user'),
    path('menu/', views.menu_management, name='menu-management'),
    path('menu/cards/', views.menu_cards_view, name='menu-cards'),
    path('menu/add/', views.add_menu_item, name='add-menu-item'),
    path('menu/<int:item_id>/edit/', views.edit_menu_item, name='edit-menu-item'),
    path('menu/<int:item_id>/delete/', views.delete_menu_item, name='delete-menu-item'),
    path('orders/', views.orders_management, name='orders-management'),
    path('orders/<int:order_id>/status/', views.update_order_status, name='update-order-status'),
    path('orders/<int:order_id>/', views.view_order, name='view-order'),
    path('reservations/', views.reservations_management, name='reservations-management'),
    path('reservations/<int:reservation_id>/edit/', views.edit_reservation, name='edit-reservation'),
    path('reservations/<int:reservation_id>/delete/', views.delete_reservation, name='delete-reservation'),
    path('payments/', views.payments_management, name='payments-management'),
    path('delivery/', views.delivery_management, name='delivery-management'),
    path('delivery/<int:delivery_id>/track/', views.track_delivery, name='track-delivery'),
    path('customer/', views.customer_dashboard, name='customer-dashboard'),
]

