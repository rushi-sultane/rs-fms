from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .models import Flight, Booking



def home(request):
    flights = Flight.objects.all()

    source = request.GET.get('source')
    destination = request.GET.get('destination')
    date = request.GET.get('date')

    if source:
        flights = flights.filter(source__icontains=source)
    if destination:
        flights = flights.filter(destination__icontains=destination)
    if date:
        flights = flights.filter(travel_date=date)

    return render(request, 'home.html', {'flights': flights})


@login_required(login_url='/login_/')
def booking(request):
    flights = Flight.objects.filter(seats_available__gt=0)

    selected_flight = None
    flight_id = request.GET.get('flight_id')

    if flight_id:
        selected_flight = get_object_or_404(Flight, id=flight_id)

    if request.method == "POST":
        flight = get_object_or_404(Flight, id=request.POST['flight_id'])
        seats = int(request.POST['seats'])

        if seats > flight.seats_available:
            return render(request, 'booking.html', {
                'flights': flights,
                'selected_flight': selected_flight,
                'error': 'Not enough seats available'
            })

        flight.seats_available -= seats
        flight.save()

        Booking.objects.create(
            user=request.user,
            flight=flight,
            seats=seats,
            total_price=seats * flight.price
        )

        return redirect('history')

    return render(request, 'booking.html', {
        'flights': flights,
        'selected_flight': selected_flight
    })


@login_required
def history(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'history.html', {'bookings': bookings})

@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    flight = booking.flight

    # restore seats
    flight.seats_available += booking.seats
    flight.save()

    # delete booking
    booking.delete()

    return redirect('history')


@login_required
def profile(request):
    return render(request, 'profile.html')


def about(request):
    return render(request, 'about.html')


def support(request):
    return render(request, 'support.html')


def login_view(request):

    # if user already logged in, redirect to home

    if request.user.is_authenticated:
        return redirect('home')
    
    error = None

    if request.method == "POST":
        user = authenticate(
            username = request.POST['username'],
            password = request.POST['password']
        )

        if user:
            login(request, user)
            next_url = request.GET.get('next')
            return redirect(next_url or 'home')
        
        else:
            error = 'Invalid username or password'

    return render(request, 'login_.html', {'error': error})


def register(request):
    if request.user.is_authenticated:
        return redirect('home')
    
    error = None

    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        # validation
        if User.objects.filter(username=username).exists():
            error = "Username already exists"
        elif User.objects.filter(email=email).exists():
            error = "Email already exists"
        else:
            # correct way
            User.objects.create_user(username=username, email=email, password=password)

            return redirect('login_')

    return render(request, 'register.html', {'error': error})


def logout_(request):
    logout(request)
    return redirect('login_')