# Restaurant Booking MVP

A full-stack web application for restaurant table reservations.

## Features

- Restaurant management (CRUD)
- Table management per restaurant
- Booking system with availability checking
- Email/phone customer notifications
- Real-time availability status
- Responsive frontend

## Tech Stack

- **Backend**: Flask, SQLAlchemy, PostgreSQL
- **Frontend**: HTML5, CSS3, JavaScript (vanilla)
- **Database**: PostgreSQL
- **Containerization**: Docker, Docker Compose

## Quick Start

### Using Docker Compose

```bash
docker-compose up -d
```

### Manual Setup

```bash
pip install -r requirements.txt
export DATABASE_URL=postgresql://postgres:postgres@localhost:5432/restaurant_booking
flask run
```

## API Endpoints

### Health Check
- `GET /api/health` - Service health status

### Restaurants
- `GET /api/restaurants` - List all restaurants
- `POST /api/restaurants` - Create restaurant
- `GET /api/restaurants/:id` - Get restaurant details
- `PUT /api/restaurants/:id` - Update restaurant
- `DELETE /api/restaurants/:id` - Delete restaurant

### Tables
- `GET /api/restaurants/:id/tables` - List tables for restaurant
- `POST /api/restaurants/:id/tables` - Add table to restaurant

### Bookings
- `GET /api/bookings` - List all bookings
- `POST /api/bookings` - Create booking
- `GET /api/bookings/:id` - Get booking details
- `PUT /api/bookings/:id` - Update booking
- `DELETE /api/bookings/:id` - Cancel booking
- `GET /api/bookings/available` - Find available tables

## Running Tests

```bash
pytest tests/
```

## License

MIT