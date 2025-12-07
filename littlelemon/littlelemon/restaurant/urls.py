from django.urls import path
from . import views

urlpatterns = [
    path('book/', views.make_reservation, name='make_reservation'),
    path('reservations/', views.reservation_page, name='all_reservations'),
    path('api/bookings/<date>/', views.bookings_by_date, name='bookings_by_date'),
]