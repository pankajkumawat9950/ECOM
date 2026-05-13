# Aurelia Luxury Bangles - Django Backend API

## Tech Stack
- **Django** & **Django REST Framework (DRF)**
- **Python**
- **SQLite** (Default, can be swapped for PostgreSQL)
- **SimpleJWT** for Authentication
- **django-filter** for Advanced Querying

## Getting Started

### Prerequisites
- Python 3.x installed

### Installation
1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run migrations:
   ```bash
   python manage.py migrate
   ```
4. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```
5. Start the server:
   ```bash
   python manage.py runserver
   ```

## API Documentation

### Authentication
- `POST /api/auth/signup/`: Create a new customer account.
- `POST /api/auth/login/`: Authenticate and receive JWT tokens.
- `POST /api/auth/token/refresh/`: Refresh an expired access token.
- `GET /api/auth/me/`: Get current user profile.

### Storefront
- `GET /api/products/`: List products with filtering and sorting.
- `GET /api/products/<id>/`: Get detailed product information.
- `GET /api/categories/`: List product categories.
- `GET /api/cart/`: Get current user's cart (includes shipping logic).
- `POST /api/cart/`: Add item to cart.
- `PATCH /api/cart/<id>/`: Update cart item quantity.
- `DELETE /api/cart/<id>/`: Remove item from cart.
- `POST /api/cart/checkout/`: Convert cart into a placed order.
- `GET /api/wishlist/`: Get user's wishlist.
- `POST /api/wishlist/toggle/<product_id>/`: Toggle item in wishlist.

### Administrative (Super Admin only)
- `GET /api/admin/stats/`: Dashboard overview statistics.
- `GET /api/admin/products/`: Manage product inventory.
- `GET /api/admin/categories/`: Manage categories.
- `GET /api/admin/orders/`: View and update customer orders.
- `GET /api/admin/customers/`: View customer list.

## Business Logic
- **Shipping**: Complimentary for orders over ₹5,000. ₹250 fee for orders under ₹5,000.
- **Jewelry Standards**: All products are marked as "BIS Hallmarked" in metadata during admin creation.
- **Sizing**: Bangle sizes are handled as lists in JSON format.
