# License Manager API

A Django REST API for managing software licenses, subscription plans, and device activations.

## Features

- 🔐 JWT Authentication
- 👤 User Management
- 📦 Product & Subscription Management
- 🔑 License Key Generation & Management
- 💻 Device Activation & Tracking
- 🛡️ Secure API with Token-based Auth
- 📊 Admin Panel

## Tech Stack

- Django 5.2+
- Django REST Framework
- SimpleJWT for authentication
- MySQL Database
- PyMySQL

## Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd license_manager
```

2. Create a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your database credentials and secret key
```

5. Generate a new Django secret key:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```
Add this to your `.env` file as `SECRET_KEY`.

6. Run migrations:
```bash
python manage.py migrate
```

7. Create a superuser:
```bash
python manage.py createsuperuser
```

8. Load sample data (optional):
```bash
python manage.py create_sample_data
```

9. Run the development server:
```bash
python manage.py runserver
```

## API Documentation

See `API_ENDPOINTS.txt` for complete API documentation including:
- All available endpoints
- Request/response examples
- Authentication details
- cURL and PowerShell examples

## Quick Start

1. **Register a user:**
```bash
POST /api/accounts/register/
```

2. **Login and get token:**
```bash
POST /api/accounts/token/
```

3. **Access protected endpoints:**
```bash
GET /api/accounts/me/
Authorization: Bearer <your-token>
```

## Project Structure

```
license_manager/
├── accounts/          # User authentication & management
├── licenses/          # License keys & device management
├── subscriptions/     # Products & subscription plans
├── backend/           # Django settings & configuration
├── requirements.txt   # Python dependencies
├── API_ENDPOINTS.txt  # Complete API documentation
└── manage.py
```

## Key Features

### Authentication
- JWT token-based authentication
- User registration and login
- Token refresh mechanism

### License Management
- Generate unique license keys
- Track device activations
- Enforce device limits
- Monitor license expiration

### Subscription Plans
- Multiple products support
- Flexible subscription durations
- Price management

### Security
- Environment-based configuration
- Secure password validation
- User-specific data filtering
- Token expiration handling

## Admin Panel

Access the Django admin panel at `http://127.0.0.1:8000/admin/` to:
- Manage users
- Create/edit products
- Configure subscription plans
- View licenses and devices

## Environment Variables

Required environment variables (see `.env.example`):

```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=your_db_name
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=your_db_host
DB_PORT=3306
DB_CA_PATH=path/to/ca-cert.pem
```

## API Testing

See `TROUBLESHOOTING.txt` for common issues and testing examples.

## License

[Your License Here]

## Contributing

[Your contribution guidelines]

## Support

For issues and questions, please open an issue on GitHub.
