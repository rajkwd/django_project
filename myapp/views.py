from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import auth, messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from datetime import datetime, timedelta
from .models import Car, Booking, Contact

# Create your views here.

def index(request):
    cars = Car.objects.filter(available=True)[:6]  # Show 6 available cars on homepage
    return render(request, 'index.html', {'cars': cars})

def about(request):
    return render(request, 'about.html')

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '')
        phone = request.POST.get('phone', '')
        email = request.POST.get('email', '')
        message = request.POST.get('message', '')
        
        if name and email and message:
            Contact.objects.create(
                name=name,
                phone=phone,
                email=email,
                message=message
            )
            messages.success(request, 'Thank you for contacting us! We will get back to you soon.')
            return redirect('/contact/')
        else:
            messages.error(request, 'Please fill in all required fields.')
    
    return render(request, 'contact.html')

def car(request):
    cars = Car.objects.filter(available=True)
    search_query = request.GET.get('search', '')
    
    if search_query:
        cars = cars.filter(
            Q(name__icontains=search_query) |
            Q(brand__icontains=search_query) |
            Q(model__icontains=search_query)
        )
    
    return render(request, 'car.html', {'cars': cars, 'search_query': search_query})

def blog(request):
    return render(request, 'blog.html')

def login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        un = request.POST.get('uname', '').strip()
        p1 = request.POST.get('Pass1', '')

        if not un or not p1:
            messages.error(request, 'Please enter both username and password!')
            return redirect('login')

        user = auth.authenticate(username=un, password=p1)

        if user is not None:
            auth.login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password!')
            return redirect('login')

    return render(request, 'login.html')

def register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        fn = request.POST.get('fname', '').strip()
        ln = request.POST.get('lname', '').strip()
        em = request.POST.get('email', '').strip()
        un = request.POST.get('uname', '').strip()
        p1 = request.POST.get('pass1', '')
        p2 = request.POST.get('pass2', '')

        # Validation
        if not all([fn, ln, em, un, p1, p2]):
            messages.error(request, 'Please fill in all fields!')
            return redirect('register')

        if len(p1) < 6:
            messages.error(request, 'Password must be at least 6 characters long!')
            return redirect('register')

        if p1 != p2:
            messages.error(request, 'Passwords do not match!')
            return redirect('register')

        if User.objects.filter(username=un).exists():
            messages.error(request, 'Username already exists!')
            return redirect('register')
        
        if User.objects.filter(email=em).exists():
            messages.error(request, 'Email already exists!')
            return redirect('register')

        try:
            user = User.objects.create_user(
                first_name=fn,
                last_name=ln,
                username=un,
                email=em,
                password=p1
            )
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
        except Exception as e:
            messages.error(request, f'Error creating account: {str(e)}')
            return redirect('register')

    return render(request, 'register.html')

@login_required
def logout(request):
    auth.logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('/')

@login_required
def book_car(request, car_id):
    car = get_object_or_404(Car, id=car_id, available=True)
    
    if request.method == 'POST':
        pick_up_location = request.POST.get('pick_up_location', '')
        drop_location = request.POST.get('drop_location', '')
        pick_up_date_str = request.POST.get('pick_up_date', '')
        return_date_str = request.POST.get('return_date', '')
        
        try:
            pick_up_date = datetime.strptime(pick_up_date_str, '%Y-%m-%d').date()
            return_date = datetime.strptime(return_date_str, '%Y-%m-%d').date()
            
            if return_date <= pick_up_date:
                messages.error(request, 'Return date must be after pick-up date!')
                return redirect(f'/car/{car_id}/book/')
            
            days = (return_date - pick_up_date).days
            total_price = car.price_per_day * days
            
            booking = Booking.objects.create(
                user=request.user,
                car=car,
                pick_up_location=pick_up_location,
                drop_location=drop_location,
                pick_up_date=pick_up_date,
                return_date=return_date,
                total_price=total_price
            )
            
            messages.success(request, f'Booking created successfully! Total: ${total_price:.2f}')
            return redirect('/my-bookings/')
            
        except ValueError:
            messages.error(request, 'Invalid date format!')
            return redirect(f'/car/{car_id}/book/')
    
    return render(request, 'book_car.html', {'car': car})

@login_required
def dashboard(request):
    user_bookings = Booking.objects.filter(user=request.user).order_by('-created_at')[:5]
    total_bookings = Booking.objects.filter(user=request.user).count()
    active_bookings = Booking.objects.filter(user=request.user, status__in=['pending', 'confirmed']).count()
    cars = Car.objects.filter(available=True)[:6]
    
    context = {
        'user_bookings': user_bookings,
        'total_bookings': total_bookings,
        'active_bookings': active_bookings,
        'cars': cars,
    }
    return render(request, 'dashboard.html', context)

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'my_bookings.html', {'bookings': bookings})
