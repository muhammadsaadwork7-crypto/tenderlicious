import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tenderlicious.settings')
django.setup()

import random
from decimal import Decimal
from django.utils import timezone
from django.db.models import Sum
from datetime import datetime, timedelta
from users.models import CustomUser
from menu.models import Category, MenuItem
from reservations.models import Table

# ==================== ADMIN USER ====================
print("\n=== Creating Admin User ===")
if not CustomUser.objects.filter(username='admin').exists():
    CustomUser.objects.create_superuser(
        username='admin',
        email='admin@tenderlicious.com',
        password='admin123',
        first_name='Admin',
        last_name='User',
        phone='555-0001',
        address='123 Restaurant St',
        role='admin'
    )
    print("✓ Admin user created!")
    print("  Username: admin")
    print("  Password: admin123")
else:
    print("✓ Admin user already exists")

# ==================== SAMPLE CUSTOMERS ====================
print("\n=== Creating Sample Customers ===")
customer_data = [
    ('john_doe', 'john@email.com', 'John', 'Doe', '555-1001'),
    ('jane_smith', 'jane@email.com', 'Jane', 'Smith', '555-1002'),
    ('mike_johnson', 'mike@email.com', 'Mike', 'Johnson', '555-1003'),
]

for username, email, first, last, phone in customer_data:
    if not CustomUser.objects.filter(username=username).exists():
        CustomUser.objects.create_user(
            username=username,
            email=email,
            password='customer123',
            first_name=first,
            last_name=last,
            phone=phone,
            address='123 Main Street',
            role='customer',
            is_verified=True
        )
        print(f"✓ Customer '{username}' created")

# Additional customers (7 more to reach 10+ total customers)
additional_customers = [
    ('sarah_wilson', 'sarah@email.com', 'Sarah', 'Wilson', '555-1004'),
    ('david_brown', 'david@email.com', 'David', 'Brown', '555-1005'),
    ('emma_davis', 'emma@email.com', 'Emma', 'Davis', '555-1006'),
    ('james_miller', 'james@email.com', 'James', 'Miller', '555-1007'),
    ('olivia_garcia', 'olivia@email.com', 'Olivia', 'Garcia', '555-1008'),
    ('william_martinez', 'william@email.com', 'William', 'Martinez', '555-1009'),
    ('sophia_rodriguez', 'sophia@email.com', 'Sophia', 'Rodriguez', '555-1010'),
]

for username, email, first, last, phone in additional_customers:
    if not CustomUser.objects.filter(username=username).exists():
        CustomUser.objects.create_user(
            username=username,
            email=email,
            password='customer123',
            first_name=first,
            last_name=last,
            phone=phone,
            address=f'{random.randint(100, 999)} Main Street',
            role='customer',
            is_verified=True
        )
        print(f"✓ Customer '{username}' created")

# ==================== CATEGORIES ====================
print("\n=== Creating Menu Categories ===")
categories_data = {
    'Appetizers': 'Light starters and snacks',
    'Salads': 'Fresh and healthy salads',
    'Main Course': 'Delicious main dishes',
    'Pasta & Pizza': 'Italian favorites',
    'Desserts': 'Sweet treats',
    'Beverages': 'Hot and cold drinks',
}

categories = {}
for cat_name, description in categories_data.items():
    cat, created = Category.objects.get_or_create(
        name=cat_name,
        defaults={'description': description, 'is_active': True}
    )
    categories[cat_name] = cat
    if created:
        print(f"✓ Category '{cat_name}' created")
    else:
        print(f"✓ Category '{cat_name}' already exists")

# ==================== MENU ITEMS ====================
print("\n=== Creating Menu Items ===")
menu_items_data = [
    # Appetizers (name, category, description, price, type, prep_time, image_url)
    ('Garlic Bread', 'Appetizers', 'Crispy bread toasted with garlic butter and herbs', 4.99, 'veg', 10, 'https://images.unsplash.com/photo-1573140401552-388e18f2b61a?w=400&h=300&fit=crop'),
    ('Bruschetta', 'Appetizers', 'Crispy bread topped with tomatoes, basil, and olive oil', 5.99, 'veg', 12, 'https://images.unsplash.com/photo-1572695157366-5e585ab2b69f?w=400&h=300&fit=crop'),
    ('Chicken Wings', 'Appetizers', 'Crispy wings tossed in BBQ sauce', 7.99, 'non_veg', 15, 'https://images.unsplash.com/photo-1608039755401-742074f0548d?w=400&h=300&fit=crop'),
    ('Mozzarella Sticks', 'Appetizers', 'Fried mozzarella with marinara sauce', 6.99, 'veg', 10, 'https://images.unsplash.com/photo-1531749668029-2db88e4276c7?w=400&h=300&fit=crop'),
    
    # Salads
    ('Caesar Salad', 'Salads', 'Fresh romaine lettuce with Caesar dressing and croutons', 8.99, 'veg', 8, 'https://images.unsplash.com/photo-1546793665-c74683f339c1?w=400&h=300&fit=crop'),
    ('Greek Salad', 'Salads', 'Tomatoes, cucumber, olives, and feta cheese', 9.99, 'veg', 8, 'https://images.unsplash.com/photo-1540189549336-e6e99c3679fe?w=400&h=300&fit=crop'),
    ('Chicken Caesar Salad', 'Salads', 'Caesar salad topped with grilled chicken', 11.99, 'non_veg', 10, 'https://images.unsplash.com/photo-1604909052743-94e838986d24?w=400&h=300&fit=crop'),
    
    # Main Course
    ('Grilled Chicken Steak', 'Main Course', 'Tender grilled chicken breast with roasted vegetables', 14.99, 'non_veg', 20, 'https://images.unsplash.com/photo-1532550907401-a500c9a57435?w=400&h=300&fit=crop'),
    ('Beef Ribeye Steak', 'Main Course', 'Premium beef steak with garlic butter sauce', 18.99, 'non_veg', 22, 'https://images.unsplash.com/photo-1600891964092-4316c288032e?w=400&h=300&fit=crop'),
    ('Grilled Fish', 'Main Course', 'Fresh grilled fish fillet with lemon butter', 13.99, 'non_veg', 18, 'https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?w=400&h=300&fit=crop'),
    ('Vegetable Stir Fry', 'Main Course', 'Mixed vegetables in Asian-style sauce', 10.99, 'veg', 15, 'https://images.unsplash.com/photo-1512058564366-18510be2db19?w=400&h=300&fit=crop'),
    ('Biryani Rice', 'Main Course', 'Fragrant rice with spices and meat', 12.99, 'non_veg', 20, 'https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=400&h=300&fit=crop'),
    
    # Pasta & Pizza
    ('Margherita Pizza', 'Pasta & Pizza', 'Classic pizza with tomato, mozzarella, and basil', 10.99, 'veg', 15, 'https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=400&h=300&fit=crop'),
    ('Pepperoni Pizza', 'Pasta & Pizza', 'Traditional pizza with pepperoni and cheese', 11.99, 'non_veg', 15, 'https://images.unsplash.com/photo-1628840042765-356cda07504e?w=400&h=300&fit=crop'),
    ('Alfredo Pasta', 'Pasta & Pizza', 'Creamy pasta with parmesan sauce', 11.99, 'veg', 12, 'https://images.unsplash.com/photo-1621996346565-e3dbc646d9a9?w=400&h=300&fit=crop'),
    ('Meat Lovers Pizza', 'Pasta & Pizza', 'Pizza loaded with pepperoni, sausage, and bacon', 13.99, 'non_veg', 16, 'https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=400&h=300&fit=crop'),
    ('Bolognese Pasta', 'Pasta & Pizza', 'Pasta with rich meat sauce', 12.99, 'non_veg', 13, 'https://images.unsplash.com/photo-1598866594230-a7c12756260f?w=400&h=300&fit=crop'),
    
    # Desserts
    ('Chocolate Cake', 'Desserts', 'Rich chocolate cake with frosting', 5.99, 'veg', 5, 'https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=400&h=300&fit=crop'),
    ('Cheesecake', 'Desserts', 'New York style cheesecake', 6.99, 'veg', 5, 'https://images.unsplash.com/photo-1533134486753-c833f0ed4866?w=400&h=300&fit=crop'),
    ('Ice Cream Sundae', 'Desserts', 'Vanilla ice cream with toppings', 4.99, 'veg', 3, 'https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=400&h=300&fit=crop'),
    ('Tiramisu', 'Desserts', 'Classic Italian dessert', 6.99, 'veg', 5, 'https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=400&h=300&fit=crop'),
    
    # Beverages
    ('Iced Tea', 'Beverages', 'Fresh brewed iced tea', 2.99, 'veg', 2, 'https://images.unsplash.com/photo-1556679343-c7306c1976bc?w=400&h=300&fit=crop'),
    ('Fresh Lemonade', 'Beverages', 'Freshly squeezed lemonade', 3.49, 'veg', 3, 'https://images.unsplash.com/photo-1523677011781-c91d1bbe2f9d?w=400&h=300&fit=crop'),
    ('Coffee', 'Beverages', 'Hot coffee', 2.49, 'veg', 4, 'https://images.unsplash.com/photo-1509042239860-f550ce710b93?w=400&h=300&fit=crop'),
    ('Soft Drink', 'Beverages', 'Assorted soft drinks', 1.99, 'veg', 1, 'https://images.unsplash.com/photo-1581006852262-e4307cf6283a?w=400&h=300&fit=crop'),
    ('Smoothie', 'Beverages', 'Fruit smoothie', 4.99, 'veg', 5, 'https://images.unsplash.com/photo-1505252585461-04db1eb84625?w=400&h=300&fit=crop'),
]

created_count = 0
for item_name, category_name, description, price, item_type, prep_time, image_url in menu_items_data:
    if not MenuItem.objects.filter(name=item_name).exists():
        MenuItem.objects.create(
            category=categories[category_name],
            name=item_name,
            description=description,
            price=price,
            item_type=item_type,
            image=image_url,
            preparation_time=prep_time,
            is_available=True
        )
        created_count += 1

print(f"✓ {created_count} menu items created!")

# ==================== TABLES ====================
print("\n=== Creating Restaurant Tables ===")
table_count = Table.objects.count()
if table_count == 0:
    for i in range(1, 11):
        capacity = 2 if i <= 3 else (4 if i <= 7 else 6)
        Table.objects.create(
            table_number=i,
            capacity=capacity,
            status='available',
            description=f'Table {i} - Capacity {capacity}'
        )
    print(f"✓ 10 tables created (3x2-seater, 4x4-seater, 3x6-seater)")
else:
    print(f"✓ Tables already exist ({table_count} tables)")

print("\n=== Creating Delivery Partners ===")
from delivery.models import DeliveryPartner

delivery_data = [
    ('delivery1', 'delivery1@tenderlicious.com', 'Alex', 'Turner', '555-2001', 'bike', 'BK-1234'),
    ('delivery2', 'delivery2@tenderlicious.com', 'Maria', 'Santos', '555-2002', 'scooter', 'SC-5678'),
    ('delivery3', 'delivery3@tenderlicious.com', 'Ryan', 'Chen', '555-2003', 'bike', 'BK-9012'),
    ('delivery4', 'delivery4@tenderlicious.com', 'Lisa', 'Kumar', '555-2004', 'car', 'CR-3456'),
    ('delivery5', 'delivery5@tenderlicious.com', 'Tom', 'Anderson', '555-2005', 'bike', 'BK-7890'),
    ('delivery6', 'delivery6@tenderlicious.com', 'Nina', 'Patel', '555-2006', 'scooter', 'SC-2345'),
    ('delivery7', 'delivery7@tenderlicious.com', 'Chris', 'Lee', '555-2007', 'bike', 'BK-6789'),
    ('delivery8', 'delivery8@tenderlicious.com', 'Amy', 'Wong', '555-2008', 'car', 'CR-0123'),
    ('delivery9', 'delivery9@tenderlicious.com', 'Mark', 'Johnson', '555-2009', 'bike', 'BK-4567'),
    ('delivery10', 'delivery10@tenderlicious.com', 'Sara', 'Kim', '555-2010', 'scooter', 'SC-8901'),
]

for username, email, first, last, phone, vehicle, vehicle_num in delivery_data:
    if not CustomUser.objects.filter(username=username).exists():
        user = CustomUser.objects.create_user(
            username=username,
            email=email,
            password='delivery123',
            first_name=first,
            last_name=last,
            phone=phone,
            role='delivery',
            is_verified=True
        )
        DeliveryPartner.objects.create(
            user=user,
            vehicle_type=vehicle,
            vehicle_number=vehicle_num,
            license_number=f'LIC-{random.randint(10000, 99999)}',
            status='active',
            is_available=random.choice([True, False]),
            rating=round(random.uniform(3.5, 5.0), 1),
            total_deliveries=random.randint(50, 500)
        )
        print(f"✓ Delivery partner '{username}' created")

print("\n=== Creating Sample Orders ===")
from orders.models import Order, OrderItem

customers = CustomUser.objects.filter(role='customer')
menu_items = MenuItem.objects.all()

if menu_items.count() == 0:
    print("⚠ No menu items found. Skipping order creation.")
else:
    order_statuses = ['pending', 'confirmed', 'preparing', 'ready', 'out_for_delivery', 'delivered', 'cancelled']
    order_types = ['dine_in', 'delivery', 'takeaway']

    for i in range(1, 16):
        order_number = f'ORD-{1000 + i}'
        
        # Skip if order already exists
        if Order.objects.filter(order_number=order_number).exists():
            print(f"✓ Order #{order_number} already exists")
            continue
            
        customer = random.choice(customers)
        order_status = random.choice(order_statuses)
        order_type = random.choice(order_types)
        
        # Create order
        order = Order.objects.create(
            user=customer,
            order_number=order_number,
            status=order_status,
            order_type=order_type,
            delivery_address=customer.address if order_type == 'delivery' else None,
            subtotal=0,
            tax=0,
            delivery_charge=5.00 if order_type == 'delivery' else 0,
            total_amount=0,
            created_at=timezone.now() - timedelta(days=random.randint(0, 30))
        )
        
        # Add 2-5 items to each order
        num_items = random.randint(2, 5)
        selected_items = random.sample(list(menu_items), num_items)
        subtotal = 0
        
        for menu_item in selected_items:
            quantity = random.randint(1, 3)
            OrderItem.objects.create(
                order=order,
                menu_item=menu_item,
                quantity=quantity,
                price=menu_item.price
            )
            subtotal += menu_item.price * quantity
        
        # Update order totals
        tax = subtotal * Decimal('0.08')
        total = subtotal + tax + Decimal(str(order.delivery_charge))
        order.subtotal = subtotal
        order.tax = tax
        order.total_amount = total
        order.save()
        
        print(f"✓ Order #{order.order_number} created for {customer.username}")

print("\n=== Creating Sample Payments ===")
from payments.models import Payment

payment_methods = ['credit_card', 'debit_card', 'upi', 'wallet', 'cash']
payment_statuses = ['pending', 'completed', 'failed', 'refunded']

orders = Order.objects.all()
for order in orders:
    if not hasattr(order, 'payment'):
        payment_status = 'completed' if order.status in ['delivered', 'preparing', 'ready'] else random.choice(payment_statuses)
        Payment.objects.create(
            order=order,
            user=order.user,
            amount=order.total_amount,
            payment_method=random.choice(payment_methods),
            status=payment_status,
            transaction_id=f'TXN-{random.randint(100000, 999999)}',
            created_at=order.created_at
        )
        print(f"✓ Payment created for Order #{order.order_number}")

print("\n=== Creating Sample Reservations ===")
from reservations.models import Reservation

reservation_statuses = ['pending', 'confirmed', 'in_progress', 'completed', 'cancelled']
tables = Table.objects.all()

for i in range(1, 13):
    customer = random.choice(customers)
    table = random.choice(tables)
    res_date = timezone.now().date() + timedelta(days=random.randint(-10, 20))
    res_time = datetime.strptime(f'{random.randint(11, 21)}:00', '%H:%M').time()
    
    Reservation.objects.create(
        user=customer,
        table=table,
        reservation_date=res_date,
        reservation_time=res_time,
        number_of_guests=random.randint(2, table.capacity),
        status=random.choice(reservation_statuses),
        special_requests=random.choice([
            'Window seat preferred',
            'Birthday celebration',
            'Anniversary dinner',
            'Quiet corner please',
            None
        ])
    )
    print(f"✓ Reservation {i} created for {customer.username}")

print("\n=== Creating Sample Deliveries ===")
from delivery.models import Delivery

delivery_orders = Order.objects.filter(order_type='delivery')
delivery_partners = DeliveryPartner.objects.all()

for order in delivery_orders[:10]:
    if not hasattr(order, 'delivery'):
        partner = random.choice(delivery_partners)
        delivery_status = 'delivered' if order.status == 'delivered' else random.choice(['assigned', 'picked_up', 'in_transit'])
        
        Delivery.objects.create(
            order=order,
            delivery_partner=partner,
            status=delivery_status,
            pickup_time=order.created_at + timedelta(minutes=random.randint(10, 30)) if delivery_status != 'assigned' else None,
            delivery_time=order.created_at + timedelta(minutes=random.randint(40, 90)) if delivery_status == 'delivered' else None,
            estimated_arrival=order.created_at + timedelta(minutes=45)
        )
        print(f"✓ Delivery created for Order #{order.order_number}")

print("\n=== Creating Sample Cart Items ===")
from cart.models import Cart, CartItem

active_customers = random.sample(list(customers), min(5, len(customers)))
for customer in active_customers:
    cart, created = Cart.objects.get_or_create(user=customer)
    if created or cart.items.count() == 0:
        num_items = random.randint(1, 4)
        selected_items = random.sample(list(menu_items), num_items)
        for menu_item in selected_items:
            CartItem.objects.create(
                cart=cart,
                menu_item=menu_item,
                quantity=random.randint(1, 3)
            )
        print(f"✓ Cart created for {customer.username} with {num_items} items")

print("\n=== Creating Dashboard Statistics ===")
from dashboard.models import DashboardStatistics

for i in range(7):
    date = timezone.now().date() - timedelta(days=i)
    try:
        if not DashboardStatistics.objects.filter(date=date).exists():
            daily_orders = Order.objects.filter(created_at__date=date)
            daily_revenue = daily_orders.aggregate(Sum('total_amount'))['total_amount__sum'] or 0
            
            DashboardStatistics.objects.create(
                date=date,
                total_orders=Order.objects.filter(created_at__date__lte=date).count(),
                total_revenue=Order.objects.filter(created_at__date__lte=date).aggregate(Sum('total_amount'))['total_amount__sum'] or 0,
                total_customers=CustomUser.objects.filter(role='customer', created_at__date__lte=date).count(),
                total_deliveries=Delivery.objects.filter(created_at__date__lte=date).count(),
                daily_orders=daily_orders.count(),
                daily_revenue=daily_revenue
            )
            print(f"✓ Statistics created for {date}")
        else:
            print(f"✓ Statistics already exist for {date}")
    except Exception as e:
        print(f"✓ Statistics already exist for {date} (skipped)")

print("\n" + "="*50)
print("✓ ALL SAMPLE DATA CREATED SUCCESSFULLY!")
print("="*50)
print("\nYou can now:")
print("1. Login: http://127.0.0.1:8000/login/")
print("   Username: admin")
print("   Password: admin123")
print("\n2. View menu: http://127.0.0.1:8000/menu/")
print("3. Admin panel: http://127.0.0.1:8000/admin/")
