from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.http import JsonResponse, HttpResponseRedirect
from django.urls import reverse
from django.core.paginator import Paginator
from django.views.decorators.http import require_POST
from django.db.models import Count, Sum, Q
from django.utils import timezone
from datetime import timedelta

from users.models import CustomUser
from orders.models import Order
from menu.models import MenuItem, Category
from reservations.models import Reservation, Table
from payments.models import Payment
from delivery.models import DeliveryPartner, Delivery
from cart.models import Cart, CartItem

from .models import DashboardStatistics
from .forms import UserForm, MenuItemForm


def home(request):
    """Public landing page; signed-in admins and customers go to their dashboards."""
    if request.user.is_authenticated:
        if getattr(request.user, 'role', None) == 'admin':
            return redirect('dashboard')
        if getattr(request.user, 'role', None) == 'customer':
            return redirect('customer-dashboard')

    categories = Category.objects.filter(is_active=True)
    featured_items = list(
        MenuItem.objects.filter(is_available=True).select_related('category').order_by('-created_at')[:12]
    )
    carousel_items = featured_items[:5]

    context = {
        'categories': categories,
        'featured_items': featured_items,
        'carousel_items': carousel_items,
        'stat_menu_items': MenuItem.objects.filter(is_available=True).count(),
        'stat_categories': categories.count(),
        'stat_tables': Table.objects.filter(status='available').count(),
    }
    return render(request, 'landing.html', context)


def login_view(request):
    """Handle user login"""
    if request.user.is_authenticated:
        if request.user.role == 'admin':
            return redirect('dashboard')
        return redirect('customer-dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            if user.role == 'admin':
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                return redirect('dashboard')
            else:
                messages.error(request, 'Only admins can access this panel.')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'login.html')


def logout_view(request):
    """Handle user logout"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')


@login_required(login_url='login')
def dashboard(request):
    """Main admin dashboard with statistics and charts"""
    
    # Check if user is admin
    if request.user.role != 'admin':
        return redirect('customer-dashboard')
    
    # Get date range for statistics
    today = timezone.now().date()
    last_7_days = today - timedelta(days=7)
    last_30_days = today - timedelta(days=30)
    
    # Calculate statistics
    total_orders = Order.objects.count()
    total_revenue = Order.objects.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    total_customers = CustomUser.objects.filter(role='customer').count()
    total_deliveries = Delivery.objects.count()
    
    # Daily statistics
    today_orders = Order.objects.filter(created_at__date=today).count()
    today_revenue = Order.objects.filter(created_at__date=today).aggregate(Sum('total_amount'))['total_amount__sum'] or 0
    
    # Orders by status
    orders_by_status = Order.objects.values('status').annotate(count=Count('id'))
    
    # Revenue by date (last 7 days)
    revenue_by_date = []
    order_by_date = []
    
    for i in range(7, 0, -1):
        date = today - timedelta(days=i)
        revenue = Order.objects.filter(created_at__date=date).aggregate(Sum('total_amount'))['total_amount__sum'] or 0
        count = Order.objects.filter(created_at__date=date).count()
        
        revenue_by_date.append({
            'date': date.strftime('%Y-%m-%d'),
            'revenue': float(revenue)
        })
        order_by_date.append({
            'date': date.strftime('%Y-%m-%d'),
            'count': count
        })
    
    # Top menu items
    top_items = MenuItem.objects.annotate(
        order_count=Count('orderitem')
    ).order_by('-order_count')[:5]
    
    # Recent orders
    recent_orders = Order.objects.select_related('user').order_by('-created_at')[:10]
    
    # Reservation statistics
    total_reservations = Reservation.objects.count()
    pending_reservations = Reservation.objects.filter(status='pending').count()
    
    # Table statistics
    available_tables = Table.objects.filter(status='available').count()
    total_tables = Table.objects.count()
    
    # Payment statistics
    payment_by_method = Payment.objects.values('payment_method').annotate(count=Count('id'))
    
    # Delivery partners
    active_delivery_partners = DeliveryPartner.objects.filter(is_available=True).count()
    
    context = {
        'total_orders': total_orders,
        'total_revenue': float(total_revenue),
        'total_customers': total_customers,
        'total_deliveries': total_deliveries,
        'today_orders': today_orders,
        'today_revenue': float(today_revenue),
        'orders_by_status': list(orders_by_status),
        'revenue_by_date': revenue_by_date,
        'order_by_date': order_by_date,
        'top_items': top_items,
        'recent_orders': recent_orders,
        'total_reservations': total_reservations,
        'pending_reservations': pending_reservations,
        'available_tables': available_tables,
        'total_tables': total_tables,
        'payment_by_method': list(payment_by_method),
        'active_delivery_partners': active_delivery_partners,
    }
    
    return render(request, 'dashboard/index.html', context)


@login_required(login_url='login')
def users_management(request):
    """Manage users"""
    if request.user.role != 'admin':
        return redirect('customer-dashboard')
    
    users_qs = CustomUser.objects.all().order_by('-created_at')
    paginator = Paginator(users_qs, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'users': page_obj.object_list,
        'total_users': users_qs.count(),
        'customers': users_qs.filter(role='customer').count(),
        'delivery_partners': users_qs.filter(role='delivery').count(),
    }
    
    return render(request, 'dashboard/users.html', context)


@login_required(login_url='login')
def add_user(request):
    """Add new user"""
    if request.user.role != 'admin':
        return redirect('customer-dashboard')
    
    if request.method == 'POST':
        try:
            username = request.POST.get('username')
            email = request.POST.get('email')
            first_name = request.POST.get('first_name')
            last_name = request.POST.get('last_name')
            password = request.POST.get('password')
            role = request.POST.get('role', 'customer')
            phone = request.POST.get('phone', '')
            
            if CustomUser.objects.filter(username=username).exists():
                messages.error(request, 'Username already exists.')
                return redirect('add-user')
            
            if CustomUser.objects.filter(email=email).exists():
                messages.error(request, 'Email already exists.')
                return redirect('add-user')
            
            user = CustomUser.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=first_name,
                last_name=last_name,
                role=role,
                phone=phone
            )
            
            messages.success(request, f'User {username} created successfully!')
            return redirect('users-management')
        except Exception as e:
            messages.error(request, f'Error creating user: {str(e)}')
    
    return render(request, 'dashboard/add_user.html')


@login_required(login_url='login')
def edit_user(request, user_id):
    if request.user.role != 'admin':
        return redirect('customer-dashboard')

    user = get_object_or_404(CustomUser, id=user_id)

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        password = request.POST.get('password')
        role = request.POST.get('role', user.role)
        phone = request.POST.get('phone', '')
        is_verified = True if request.POST.get('is_verified') == 'on' else False

        # basic uniqueness checks
        if CustomUser.objects.exclude(id=user.id).filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('edit-user', user_id=user.id)

        if CustomUser.objects.exclude(id=user.id).filter(email=email).exists():
            messages.error(request, 'Email already exists.')
            return redirect('edit-user', user_id=user.id)

        user.username = username
        user.email = email
        user.first_name = first_name
        user.last_name = last_name
        if password:
            user.set_password(password)
        user.role = role
        user.phone = phone
        user.is_verified = is_verified
        user.save()

        messages.success(request, f'User {user.username} updated successfully!')
        return redirect('users-management')

    return render(request, 'dashboard/add_user.html', {'user_obj': user, 'editing': True})


@login_required(login_url='login')
def delete_user(request, user_id):
    if request.user.role != 'admin':
        return JsonResponse({'error': 'Unauthorized'}, status=403)

    if request.method == 'POST':
        user = get_object_or_404(CustomUser, id=user_id)
        username = user.username
        user.delete()
        messages.success(request, f'User {username} deleted.')
        return redirect('users-management')

    return redirect('users-management')


@login_required(login_url='login')
def menu_management(request):
    """Manage menu items and categories"""
    if request.user.role != 'admin':
        return redirect('customer-dashboard')
    
    from menu.models import Category, MenuItem
    
    categories = Category.objects.all()
    items_qs = MenuItem.objects.select_related('category').all()
    paginator = Paginator(items_qs, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'categories': categories,
        'items': page_obj.object_list,
        'page_obj': page_obj,
        'total_items': items_qs.count(),
        'total_categories': categories.count(),
        'available_items': items_qs.filter(is_available=True).count(),
    }
    
    return render(request, 'dashboard/menu.html', context)


@login_required(login_url='login')
def add_menu_item(request):
    """Add new menu item"""
    if request.user.role != 'admin':
        return redirect('customer-dashboard')
    
    if request.method == 'POST':
        try:
            from menu.models import Category, MenuItem
            
            category_id = request.POST.get('category')
            name = request.POST.get('name')
            description = request.POST.get('description')
            price = request.POST.get('price')
            item_type = request.POST.get('item_type')
            preparation_time = request.POST.get('preparation_time')
            
            category = Category.objects.get(id=category_id)
            
            item = MenuItem.objects.create(
                category=category,
                name=name,
                description=description,
                price=price,
                item_type=item_type,
                preparation_time=preparation_time,
                image=request.FILES.get('image')
            )
            
            messages.success(request, f'Menu item "{name}" added successfully!')
            return redirect('menu-management')
        except Exception as e:
            messages.error(request, f'Error adding menu item: {str(e)}')
    
    from menu.models import Category
    categories = Category.objects.all()
    return render(request, 'dashboard/add_menu_item.html', {'categories': categories})


@login_required(login_url='login')
def edit_menu_item(request, item_id):
    if request.user.role != 'admin':
        return redirect('customer-dashboard')

    from menu.models import MenuItem
    item = get_object_or_404(MenuItem, id=item_id)

    if request.method == 'POST':
        category_id = request.POST.get('category')
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        item_type = request.POST.get('item_type')
        preparation_time = request.POST.get('preparation_time')

        if category_id:
            from menu.models import Category
            item.category = Category.objects.get(id=category_id)

        item.name = name
        item.description = description
        item.price = price
        item.item_type = item_type
        item.preparation_time = preparation_time

        # replace image if provided
        image = request.FILES.get('image')
        if image:
            # existing model expects URLField; if an upload is provided, attempt to keep the file name as URL
            # fallback: ignore binary uploads — keep previous value
            try:
                item.image = request.FILES['image'].name
            except Exception:
                pass

        item.is_available = True if request.POST.get('is_available') == 'on' else False
        item.save()
        messages.success(request, f'Menu item "{item.name}" updated!')
        return redirect('menu-management')

    from menu.models import Category
    categories = Category.objects.all()
    return render(request, 'dashboard/add_menu_item.html', {'categories': categories, 'item_obj': item, 'editing': True})


@login_required(login_url='login')
def delete_menu_item(request, item_id):
    if request.user.role != 'admin':
        return JsonResponse({'error': 'Unauthorized'}, status=403)

    if request.method == 'POST':
        from menu.models import MenuItem
        item = get_object_or_404(MenuItem, id=item_id)
        name = item.name
        item.delete()
        messages.success(request, f'Menu item "{name}" deleted.')
        return redirect('menu-management')

    return redirect('menu-management')


@login_required(login_url='login')
def orders_management(request):
    """Manage orders"""
    if request.user.role != 'admin':
        return redirect('customer-dashboard')
    
    orders_qs = Order.objects.select_related('user').prefetch_related('items').order_by('-created_at')

    # Filter by status if provided
    status = request.GET.get('status')
    if status:
        orders_qs = orders_qs.filter(status=status)

    paginator = Paginator(orders_qs, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'orders': page_obj.object_list,
        'page_obj': page_obj,
        'total_orders': Order.objects.count(),
        'pending_orders': Order.objects.filter(status='pending').count(),
        'delivered_orders': Order.objects.filter(status='delivered').count(),
        'cancelled_orders': Order.objects.filter(status='cancelled').count(),
        'current_status': status,
    }
    
    return render(request, 'dashboard/orders.html', context)


@login_required(login_url='login')
def update_order_status(request, order_id):
    """Update order status"""
    if request.user.role != 'admin':
        return JsonResponse({'error': 'Unauthorized'}, status=403)
    
    if request.method == 'POST':
        try:
            order = Order.objects.get(id=order_id)
            status = request.POST.get('status')
            
            if status in dict(Order.ORDER_STATUS):
                order.status = status
                order.save()
                return JsonResponse({'success': True, 'message': 'Order status updated!'})
            else:
                return JsonResponse({'success': False, 'message': 'Invalid status'})
        except Order.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Order not found'})


@login_required(login_url='login')
def view_order(request, order_id):
    if request.user.role != 'admin':
        return redirect('customer-dashboard')

    order = get_object_or_404(Order, id=order_id)
    return render(request, 'dashboard/order_detail.html', {'order': order})


@login_required(login_url='login')
def reservations_management(request):
    """Manage table reservations"""
    if request.user.role != 'admin':
        return redirect('customer-dashboard')
    
    reservations_qs = Reservation.objects.select_related('user', 'table').order_by('-reservation_date')
    paginator = Paginator(reservations_qs, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    reservations = page_obj.object_list
    tables = Table.objects.all()
    
    context = {
        'reservations': reservations,
        'page_obj': page_obj,
        'tables': tables,
        'total_reservations': reservations_qs.count(),
        'pending_reservations': reservations_qs.filter(status='pending').count(),
        'confirmed_reservations': reservations_qs.filter(status='confirmed').count(),
    }
    
    return render(request, 'dashboard/reservations.html', context)


@login_required(login_url='login')
def edit_reservation(request, reservation_id):
    if request.user.role != 'admin':
        return redirect('customer-dashboard')

    reservation = get_object_or_404(Reservation, id=reservation_id)
    tables = Table.objects.all()

    if request.method == 'POST':
        try:
            reservation.reservation_date = request.POST.get('reservation_date') or reservation.reservation_date
            reservation.reservation_time = request.POST.get('reservation_time') or reservation.reservation_time
            reservation.number_of_guests = int(request.POST.get('number_of_guests') or reservation.number_of_guests)
            table_id = request.POST.get('table')
            reservation.special_requests = request.POST.get('special_requests', reservation.special_requests)
            reservation.status = request.POST.get('status', reservation.status)

            if table_id:
                reservation.table = Table.objects.get(id=table_id)

            reservation.save()
            messages.success(request, 'Reservation updated.')
            return redirect('reservations-management')
        except Exception as e:
            messages.error(request, f'Error updating reservation: {e}')

    return render(request, 'dashboard/edit_reservation.html', {'reservation': reservation, 'tables': tables})


@login_required(login_url='login')
def delete_reservation(request, reservation_id):
    if request.user.role != 'admin':
        return JsonResponse({'error': 'Unauthorized'}, status=403)

    if request.method == 'POST':
        reservation = get_object_or_404(Reservation, id=reservation_id)
        reservation.delete()
        messages.success(request, 'Reservation deleted.')
        return redirect('reservations-management')

    return redirect('reservations-management')


@login_required(login_url='login')
def payments_management(request):
    """Manage payments"""
    if request.user.role != 'admin':
        return redirect('customer-dashboard')
    
    payments_qs = Payment.objects.select_related('user', 'order').order_by('-created_at')
    paginator = Paginator(payments_qs, 10)
    page_obj = paginator.get_page(request.GET.get('page'))

    context = {
        'payments': page_obj.object_list,
        'page_obj': page_obj,
        'total_payments': payments_qs.count(),
        'completed_payments': payments_qs.filter(status='completed').count(),
        'pending_payments': payments_qs.filter(status='pending').count(),
        'total_revenue': payments_qs.filter(status='completed').aggregate(Sum('amount'))['amount__sum'] or 0,
    }
    
    return render(request, 'dashboard/payments.html', context)


@login_required(login_url='login')
def delivery_management(request):
    """Manage deliveries and delivery partners"""
    if request.user.role != 'admin':
        return redirect('customer-dashboard')
    
    deliveries_qs = Delivery.objects.select_related('order', 'delivery_partner').order_by('-created_at')
    paginator = Paginator(deliveries_qs, 10)
    page_obj = paginator.get_page(request.GET.get('page'))
    delivery_partners = DeliveryPartner.objects.select_related('user').all()

    context = {
        'deliveries': page_obj.object_list,
        'page_obj': page_obj,
        'delivery_partners': delivery_partners,
        'total_deliveries': deliveries_qs.count(),
        'completed_deliveries': deliveries_qs.filter(status='delivered').count(),
        'in_transit_deliveries': deliveries_qs.filter(status='in_transit').count(),
    }
    
    return render(request, 'dashboard/delivery.html', context)


@login_required(login_url='login')
def track_delivery(request, delivery_id):
    if request.user.role != 'admin':
        return redirect('customer-dashboard')

    delivery = get_object_or_404(Delivery, id=delivery_id)
    # In a fuller implementation we'd return live coordinates; for now show details page
    return render(request, 'dashboard/delivery_detail.html', {'delivery': delivery})


@login_required(login_url='login')
def customer_dashboard(request):
    """Customer dashboard"""
    if request.user.role != 'customer':
        return redirect('dashboard')
    
    # Get customer's orders
    orders = Order.objects.filter(user=request.user).order_by('-created_at')[:5]
    reservations = Reservation.objects.filter(user=request.user).order_by('-reservation_date')[:3]
    
    context = {
        'orders': orders,
        'reservations': reservations,
        'total_orders': Order.objects.filter(user=request.user).count(),
        'total_spent': Order.objects.filter(user=request.user).aggregate(Sum('total_amount'))['total_amount__sum'] or 0,
    }
    
    return render(request, 'dashboard/customer_dashboard.html', context)


def menu_cards_view(request):
    """Display menu items in card format"""
    menu_items = MenuItem.objects.filter(is_available=True).select_related('category')
    categories = Category.objects.filter(is_active=True)
    
    # Calculate statistics
    available_count = menu_items.count()
    total_items = MenuItem.objects.count()
    avg_price = menu_items.aggregate(avg=Sum('price') / Count('id'))['avg'] or 0
    
    # Get date range for charts
    today = timezone.now().date()
    
    # Revenue by date (last 7 days)
    revenue_by_date = []
    order_by_date = []
    
    for i in range(7, 0, -1):
        date = today - timedelta(days=i)
        revenue = Order.objects.filter(created_at__date=date).aggregate(Sum('total_amount'))['total_amount__sum'] or 0
        count = Order.objects.filter(created_at__date=date).count()
        
        revenue_by_date.append({
            'date': date.strftime('%Y-%m-%d'),
            'revenue': float(revenue)
        })
        order_by_date.append({
            'date': date.strftime('%Y-%m-%d'),
            'count': count
        })
    
    context = {
        'menu_items': menu_items,
        'categories': categories,
        'available_count': available_count,
        'total_items': total_items,
        'avg_price': f'${avg_price:.2f}',
        'revenue_by_date': revenue_by_date,
        'order_by_date': order_by_date,
    }
    
    return render(request, 'dashboard/menu_cards.html', context)
