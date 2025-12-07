from django.shortcuts import render, redirect
from datetime import date, datetime
from .models import Reservation
from .forms import ReservationForm 
from django.core.serializers import serialize
import json
from django.http import JsonResponse

def make_reservation(request):
    current_date = date.today()

    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            Reservation.objects.create(
                name=form.cleaned_data['name'],
                reservation_date=form.cleaned_data['reservation_date'],
                reservation_time=form.cleaned_data['reservation_time'] 
            )
            return redirect('all_reservations')
    else:
        form = ReservationForm() 

    existing_bookings = Reservation.objects.filter(reservation_date=current_date).order_by('reservation_time')
    
    if not existing_bookings.exists():
        example_bookings = [
            {'name': 'Jimmy Doe', 'time_display': '7 PM'},
            {'name': 'Jane Doe', 'time_display': '5 PM'},
        ]
    else:
        example_bookings = [{'name': booking.name, 'time_display': booking.reservation_time.strftime('%I %p').lstrip('0')} for booking in existing_bookings]

    context = {
        'form': form,
        'bookings': example_bookings,
        'booking_date': current_date.strftime('%Y-%m-%d'),
    }
    return render(request, 'restaurant/reservation_form.html', context)

def reservation_page(request):
    raw_json = serialize("json", Reservation.objects.all())
    python_data = json.loads(raw_json)
    pretty_json = json.dumps(python_data, indent=4)
    return render(request, "restaurant/all_reservations.html", {"json_data": pretty_json})

def bookings_by_date(request, date):
    try:
        date_obj = datetime.strptime(date, "%Y-%m-%d").date()
    except ValueError:
        return JsonResponse({"error": "Invalid date format"}, status=400)

    bookings = Reservation.objects.filter(reservation_date=date_obj).order_by('reservation_time')
    data = [
        {
            "name": b.name,
            "reservation_time": b.reservation_time.strftime("%I:%M %p")
        }
        for b in bookings
    ]
    return JsonResponse({"bookings": data})