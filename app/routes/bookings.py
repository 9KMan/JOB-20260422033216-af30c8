from flask import Blueprint, request, jsonify
from datetime import datetime, date, time
from app import db
from app.models import Booking, Table

bp = Blueprint('bookings', __name__, url_prefix='/api/bookings')

@bp.route('', methods=['GET'])
def get_bookings():
    bookings = Booking.query.all()
    return jsonify([b.to_dict() for b in bookings])

@bp.route('/<int:id>', methods=['GET'])
def get_booking(id):
    booking = Booking.query.get_or_404(id)
    return jsonify(booking.to_dict())

@bp.route('', methods=['POST'])
def create_booking():
    data = request.get_json()
    booking_date = datetime.strptime(data['booking_date'], '%Y-%m-%d').date()
    booking_time = datetime.strptime(data['booking_time'], '%H:%M').time()

    table = Table.query.get(data['table_id'])
    if not table or table.capacity < data['party_size']:
        return jsonify({'error': 'Table capacity insufficient'}), 400

    existing = Booking.query.filter(
        Booking.table_id == data['table_id'],
        Booking.booking_date == booking_date,
        Booking.booking_time == booking_time,
        Booking.status != 'cancelled'
    ).first()
    if existing:
        return jsonify({'error': 'Table already booked at this time'}), 400

    booking = Booking(
        restaurant_id=data['restaurant_id'],
        table_id=data['table_id'],
        customer_name=data['customer_name'],
        customer_email=data.get('customer_email'),
        customer_phone=data.get('customer_phone'),
        booking_date=booking_date,
        booking_time=booking_time,
        party_size=data['party_size'],
        special_requests=data.get('special_requests'),
        status='confirmed'
    )
    db.session.add(booking)
    db.session.commit()
    return jsonify(booking.to_dict()), 201

@bp.route('/<int:id>', methods=['PUT'])
def update_booking(id):
    booking = Booking.query.get_or_404(id)
    data = request.get_json()
    for key in ['customer_name', 'customer_email', 'customer_phone', 'party_size', 'special_requests', 'status']:
        if key in data:
            setattr(booking, key, data[key])
    db.session.commit()
    return jsonify(booking.to_dict())

@bp.route('/<int:id>', methods=['DELETE'])
def cancel_booking(id):
    booking = Booking.query.get_or_404(id)
    booking.status = 'cancelled'
    db.session.commit()
    return jsonify(booking.to_dict())

@bp.route('/restaurant/<int:restaurant_id>', methods=['GET'])
def get_restaurant_bookings(restaurant_id):
    bookings = Booking.query.filter_by(restaurant_id=restaurant_id).all()
    return jsonify([b.to_dict() for b in bookings])

@bp.route('/available', methods=['GET'])
def get_available_tables():
    restaurant_id = request.args.get('restaurant_id', type=int)
    booking_date = request.args.get('date')
    party_size = request.args.get('party_size', type=int)

    if not restaurant_id or not booking_date:
        return jsonify({'error': 'restaurant_id and date required'}), 400

    date_obj = datetime.strptime(booking_date, '%Y-%m-%d').date()
    booked_table_ids = [b.table_id for b in Booking.query.filter(
        Booking.restaurant_id == restaurant_id,
        Booking.booking_date == date_obj,
        Booking.status != 'cancelled'
    ).all()]

    tables = Table.query.filter(
        Table.restaurant_id == restaurant_id,
        Table.capacity >= party_size if party_size else True,
        ~Table.id.in_(booked_table_ids)
    ).all()

    return jsonify([t.to_dict() for t in tables])