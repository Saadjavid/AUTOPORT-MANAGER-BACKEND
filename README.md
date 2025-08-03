# AutoPort Manager - Django Backend

A comprehensive Django REST API backend for AutoPort Manager, a car import/export inventory management system.

## Features

- **Authentication System**: JWT-based authentication with user registration and login
- **Car Inventory Management**: Full CRUD operations for car inventory
- **Export Management**: Track and manage export operations
- **Dashboard Analytics**: Real-time statistics and analytics
- **File Upload**: Image and document upload functionality
- **User Management**: Profile management and user roles
- **Search & Filter**: Advanced search and filtering capabilities

## Technology Stack

- **Django 5.2.4**: Web framework
- **Django REST Framework 3.16.0**: API framework
- **Django CORS Headers 4.7.0**: Cross-origin resource sharing
- **SQLite**: Database (can be changed to PostgreSQL/MySQL for production)

## Project Structure

```
backend/
├── autoport_backend/          # Main project settings
├── authentication/            # User authentication
├── cars/                     # Car inventory management
├── dashboard/                # Analytics and statistics
├── exports/                  # Export management
├── users/                    # User profile management
├── uploads/                  # File upload functionality
├── media/                    # Uploaded files
├── requirements.txt          # Python dependencies
└── README.md                # This file
```

## Installation & Setup

### Prerequisites

- Python 3.8+
- pip

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**
   ```bash
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run development server**
   ```bash
   python manage.py runserver
   ```

## API Endpoints

### Authentication

- `POST /api/auth/login/` - User login
- `POST /api/auth/register/` - User registration
- `POST /api/auth/logout/` - User logout

### Cars

- `GET /api/cars/` - List cars (with search/filter)
- `POST /api/cars/create/` - Create new car
- `GET /api/cars/{id}/` - Get car details
- `PUT /api/cars/{id}/update/` - Update car
- `DELETE /api/cars/{id}/delete/` - Delete car

### Dashboard

- `GET /api/dashboard/stats/` - Get dashboard statistics
- `GET /api/dashboard/analytics/` - Get analytics data
- `GET /api/dashboard/search/` - Search functionality

### Exports

- `GET /api/exports/` - List exports
- `POST /api/exports/create/` - Create new export
- `GET /api/exports/{id}/` - Get export details
- `PUT /api/exports/{id}/update/` - Update export
- `PUT /api/exports/{id}/status/` - Update export status
- `DELETE /api/exports/{id}/delete/` - Delete export

### Users

- `GET /api/users/profile/` - Get user profile
- `PUT /api/users/profile/update/` - Update user profile

### Uploads

- `POST /api/upload/image/` - Upload image file

## Request/Response Format

### Success Response
```json
{
  "success": true,
  "data": {...}
}
```

### Error Response
```json
{
  "success": false,
  "error": {
    "code": "ERROR_CODE",
    "message": "Error message",
    "details": {...}
  }
}
```

## Authentication

All protected endpoints require authentication. Include the token in the Authorization header:

```
Authorization: Token <your_token_here>
```

## Database Models

### CustomUser
- email, first_name, last_name, role, company, phone, avatar_url

### Car
- model, year, quantity, price, status, country, image, total_value

### Export
- destination_country, shipping_method, status, expected_delivery_date, tracking_number, notes

### ExportItem
- export, car, quantity

### FileUpload
- file, filename, file_type, file_size, mime_type

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Migrations
```bash
python manage.py makemigrations <app_name>
```

### Applying Migrations
```bash
python manage.py migrate
```

### Admin Interface
Access the Django admin interface at `http://localhost:8000/admin/`

## Production Deployment

1. Set `DEBUG = False` in settings.py
2. Configure a production database (PostgreSQL/MySQL)
3. Set up static file serving
4. Configure environment variables
5. Use a production WSGI server (Gunicorn/uWSGI)

## API Documentation

For detailed API documentation, refer to the individual endpoint documentation in the views files.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

This project is licensed under the MIT License. 