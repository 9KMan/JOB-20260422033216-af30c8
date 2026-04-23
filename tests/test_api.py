import pytest
from app import create_app, db
from app.models import Restaurant, Table, Booking

@pytest.fixture
def app():
    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

def test_health_check(client):
    res = client.get('/api/health')
    assert res.status_code == 200
    assert res.json['status'] == 'healthy'

def test_create_restaurant(client):
    res = client.post('/api/restaurants', json={'name': 'Test Restaurant', 'cuisine_type': 'Italian'})
    assert res.status_code == 201
    assert res.json['name'] == 'Test Restaurant'

def test_get_restaurants(client):
    client.post('/api/restaurants', json={'name': 'Restaurant 1'})
    client.post('/api/restaurants', json={'name': 'Restaurant 2'})
    res = client.get('/api/restaurants')
    assert res.status_code == 200
    assert len(res.json) == 2

def test_create_booking(client):
    r = client.post('/api/restaurants', json={'name': 'Test Restaurant'}).json
    t = client.post(f"/api/restaurants/{r['id']}/tables", json={'table_number': 1, 'capacity': 4}).json
    res = client.post('/api/bookings', json={
        'restaurant_id': r['id'], 'table_id': t['id'],
        'customer_name': 'John Doe', 'booking_date': '2026-05-01', 'booking_time': '19:00', 'party_size': 2
    })
    assert res.status_code == 201
    assert res.json['customer_name'] == 'John Doe'

def test_double_booking_fails(client):
    r = client.post('/api/restaurants', json={'name': 'Test Restaurant'}).json
    t = client.post(f"/api/restaurants/{r['id']}/tables", json={'table_number': 1, 'capacity': 4}).json
    client.post('/api/bookings', json={
        'restaurant_id': r['id'], 'table_id': t['id'],
        'customer_name': 'John', 'booking_date': '2026-05-01', 'booking_time': '19:00', 'party_size': 2
    })
    res = client.post('/api/bookings', json={
        'restaurant_id': r['id'], 'table_id': t['id'],
        'customer_name': 'Jane', 'booking_date': '2026-05-01', 'booking_time': '19:00', 'party_size': 2
    })
    assert res.status_code == 400