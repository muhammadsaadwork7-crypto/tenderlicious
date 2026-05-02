# Tenderlicious - Restaurant Management System

A comprehensive Django-based restaurant management system for dine-in and food delivery operations with a professional admin dashboard.

## Project Overview

Tenderlicious is a complete restaurant management solution featuring:
- **User Management**: Admin, customers, and delivery partners
- **Menu Management**: Categories and menu items with pricing
- **Cart System**: Shopping cart functionality
- **Order Management**: Complete order lifecycle tracking
- **Table Reservations**: Dine-in table booking system
- **Payment Processing**: Multiple payment methods
- **Delivery Management**: Delivery partner management and order tracking
- **Professional Dashboard**: Real-time statistics, charts, and analytics
- **Admin Panel**: Complete control over all system aspects

## Project Structure

```
tenderlicious/
├── manage.py
├── tenderlicious/              # Project settings
│   ├── settings.py            # Configuration
│   ├── urls.py                # URL routing
│   ├── asgi.py
│   └── wsgi.py
├── users/                      # User management
│   ├── models.py              # CustomUser model
│   ├── admin.py               # Admin configuration
│   └── ...
├── menu/                       # Menu management
│   ├── models.py              # Category, MenuItem models
│   ├── admin.py
│   └── ...
├── cart/                       # Shopping cart
│   ├── models.py              # Cart, CartItem models
│   └── ...
├── orders/                     # Order management
│   ├── models.py              # Order, OrderItem models
│   └── ...
├── reservations/              # Table reservations
│   ├── models.py              # Table, Reservation models
│   └── ...
├── payments/                  # Payment processing
│   ├── models.py              # Payment model
│   └── ...
├── delivery/                  # Delivery management
│   ├── models.py              # DeliveryPartner, Delivery models
│   └── ...
├── dashboard/                 # Admin dashboard
│   ├── views.py               # All views
│   ├── urls.py                # URL patterns
│   └── models.py
├── templates/
│   ├── login.html             # Login page
│   ├── base_dashboard.html    # Base template
│   └── dashboard/             # Dashboard templates
│       ├── index.html         # Main dashboard
│       ├── users.html
│       ├── menu.html
│       ├── orders.html
│       ├── reservations.html
│       ├── payments.html
│       ├── delivery.html
│       └── customer_dashboard.html
└── static/
    ├── css/
    └── js/
```

## Database Models

### Users Module
- **CustomUser**: Extended Django User model with roles (admin, customer, delivery)
  - Fields: username, email, phone, address, role, profile_picture, is_verified

### Menu Module
- **Category**: Food categories (Appetizers, Main Course, etc.)
- **MenuItem**: Individual menu items with price, type (veg/non-veg/vegan), and preparation time

### Cart Module
- **Cart**: Shopping cart for each user
- **CartItem**: Items in the cart with quantity

### Orders Module
- **Order**: Customer orders with status tracking (pending, confirmed, preparing, etc.)
- **OrderItem**: Individual items in each order

### Reservations Module
- **Table**: Dining tables with capacity and status
- **Reservation**: Table reservations with date, time, and status

### Payments Module
- **Payment**: Payment records with status and method (credit card, debit card, UPI, cash, wallet)

### Delivery Module
- **DeliveryPartner**: Delivery staff with ratings and vehicle info
- **Delivery**: Delivery tracking for orders

### Dashboard Module
- **DashboardStatistics**: Daily statistics for analytics

## Key Features

### 1. Admin Dashboard
- **Real-time Statistics**: Total orders, revenue, customers, deliveries
- **Revenue Charts**: Line charts showing revenue trends (last 7 days)
- **Order Charts**: Bar charts showing order volume
- **Status Distribution**: Pie charts for order and payment methods
- **Recent Orders**: Quick view of latest orders
- **Responsive Design**: Works on desktop and mobile

### 2. User Management
- Create, edit, and delete users
- Assign roles (admin, customer, delivery)
- Track user verification status
- Search and filter users

### 3. Menu Management
- Add/edit menu items with images
- Organize items by categories
- Set prices and preparation times
- Mark items as available/unavailable
- Track item popularity

### 4. Order Management
- View all orders with filters
- Update order status in real-time
- View order details and items
- Track order timeline

### 5. Table Reservations
- Manage restaurant tables
- View reservations
- Assign tables to reservations
- Track reservation status

### 6. Payment Management
- Track all payments
- Multiple payment methods
- Payment status monitoring
- Revenue tracking

### 7. Delivery Management
- Manage delivery partners
- View delivery status
- Track deliveries in real-time
- Partner performance metrics

## Installation & Setup

### 1. Clone/Create Project
```bash
cd d:\Django
django-admin startproject tenderlicious
cd tenderlicious
```

### 2. Create Virtual Environment (Optional but Recommended)
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install django
```

### 4. Create Database Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Admin User
```bash
python create_sample_data.py
```
**Credentials:**
- Username: `admin`
- Password: `admin123`

### 6. Run Development Server
```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## Accessing the System

### Admin Dashboard
- **URL**: `http://127.0.0.1:8000/login/`
- **Username**: `admin`
- **Password**: `admin123`

### Django Admin Panel
- **URL**: `http://127.0.0.1:8000/admin/`
- **Username**: `admin`
- **Password**: `admin123`

## Dashboard Features

### Statistics Cards
- Total Orders
- Total Revenue
- Total Customers
- Total Deliveries
- Today's Orders
- Today's Revenue
- Total Reservations
- Tables Available

### Charts & Graphs
1. **Revenue Trend** (Last 7 Days)
   - Line chart showing revenue progression
   - Interactive data points

2. **Orders Trend** (Last 7 Days)
   - Bar chart showing order volume
   - Daily comparison

3. **Orders by Status**
   - Pie/Doughnut chart
   - Distribution: pending, confirmed, preparing, ready, delivered, cancelled

4. **Payments by Method**
   - Pie/Doughnut chart
   - Methods: credit card, debit card, UPI, wallet, cash

### Management Sections

#### Users Management
- View all users with roles
- Add new users
- Filter by role (customer, delivery partner, admin)
- Track user status

#### Menu Management
- View all menu items
- Add new items with category, price, type
- Edit item details
- Manage availability
- Track preparation time

#### Orders Management
- View all orders
- Filter by status
- View order details
- Update status in real-time
- Track revenue per order

#### Reservations Management
- View all reservations
- Manage table assignments
- Track reservation status
- Filter by date/status

#### Payments Management
- Monitor all payments
- Track payment status
- View payment methods
- Revenue analytics

#### Delivery Management
- View delivery partners with ratings
- Monitor active deliveries
- Track delivery status
- View partner performance metrics

## URL Routes

```
/login/                           - Admin login
/logout/                          - Logout
/dashboard/                       - Main dashboard
/users/                           - Users management
/users/add/                       - Add new user
/menu/                            - Menu management
/menu/add/                        - Add new menu item
/orders/                          - Orders management
/orders/<id>/status/              - Update order status
/reservations/                    - Reservations management
/payments/                        - Payments management
/delivery/                        - Delivery management
/customer/                        - Customer dashboard
/admin/                           - Django admin panel
```

## Technology Stack

- **Backend**: Django 6.0
- **Database**: SQLite3 (default)
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Charts**: Chart.js 3.9
- **Icons**: Font Awesome 6.4
- **Authentication**: Django built-in authentication

## User Roles

### Admin
- Full access to all modules
- Can manage users, menu, orders, reservations, payments, delivery
- View analytics and statistics

### Customer
- View orders history
- Make reservations
- See delivery status
- Limited dashboard access

### Delivery Partner
- View assigned deliveries
- Update delivery status
- Track earnings
- View performance metrics

## Features Implemented

✅ User Management with roles
✅ Menu & Category management
✅ Shopping cart system
✅ Order management with status tracking
✅ Table reservation system
✅ Payment tracking
✅ Delivery management
✅ Professional admin dashboard
✅ Real-time statistics
✅ Multiple charts and graphs
✅ Login/logout with role-based access
✅ Responsive design
✅ Admin panel with CRUD operations
✅ Search and filter functionality
✅ Data validation

## Future Enhancements

- [ ] Payment gateway integration (Stripe, PayPal)
- [ ] SMS/Email notifications
- [ ] Real-time GPS tracking for deliveries
- [ ] Customer app (mobile/web)
- [ ] Review and rating system
- [ ] Loyalty program
- [ ] Inventory management
- [ ] Staff scheduling
- [ ] Recipe management
- [ ] Analytics reports export
- [ ] Multi-language support
- [ ] API for mobile apps

## Configuration

### Settings File
Key configurations in `tenderlicious/settings.py`:

```python
# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Custom User Model
AUTH_USER_MODEL = 'users.CustomUser'

# Login URL
LOGIN_URL = 'login'
LOGIN_REDIRECT_URL = 'dashboard'

# Static Files
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# Media Files
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
```

## Testing

### Admin Panel
1. Navigate to `/admin/`
2. Login with admin credentials
3. Add test data (categories, menu items, orders, etc.)
4. Verify CRUD operations work correctly

### Dashboard
1. Go to `/login/`
2. Login with admin credentials
3. Explore all dashboard sections
4. Verify charts display correctly
5. Test navigation between modules

## Troubleshooting

### Server Issues
- Make sure port 8000 is not in use
- Check Python version compatibility (3.8+)
- Verify all migrations are applied: `python manage.py migrate`

### Database Issues
- Reset database: Delete `db.sqlite3` and run migrations again
- Check for migration conflicts: `python manage.py showmigrations`

### Static Files
- Collect static files: `python manage.py collectstatic`
- Check STATIC_ROOT and STATICFILES_DIRS paths

## Production Deployment

For production deployment:

1. Set `DEBUG = False` in settings.py
2. Configure allowed hosts: `ALLOWED_HOSTS = ['yourdomain.com']`
3. Use a production database (PostgreSQL, MySQL)
4. Use a production WSGI server (Gunicorn, uWSGI)
5. Set up SSL/HTTPS
6. Configure security settings
7. Use environment variables for sensitive data

## Support & Documentation

- [Django Documentation](https://docs.djangoproject.com/)
- [Chart.js Documentation](https://www.chartjs.org/)
- [Bootstrap Documentation](https://getbootstrap.com/)

## License

This project is created for Tenderlicious restaurant management system.

## Contact

For support and inquiries, please contact the development team.

---

**Version**: 1.0
**Last Updated**: December 20, 2025
