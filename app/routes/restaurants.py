from flask import Blueprint, request, jsonify
from app import db
from app.models import Restaurant, Table

bp = Blueprint('restaurants', __name__, url_prefix='/api/restaurants')

@bp.route('', methods=['GET'])
def get_restaurants():
    restaurants = Restaurant.query.all()
    return jsonify([r.to_dict() for r in restaurants])

@bp.route('/<int:id>', methods=['GET'])
def get_restaurant(id):
    restaurant = Restaurant.query.get_or_404(id)
    return jsonify(restaurant.to_dict())

@bp.route('', methods=['POST'])
def create_restaurant():
    data = request.get_json()
    restaurant = Restaurant(
        name=data['name'],
        description=data.get('description'),
        cuisine_type=data.get('cuisine_type'),
        address=data.get('address'),
        phone=data.get('phone'),
        email=data.get('email'),
        opening_hours=data.get('opening_hours')
    )
    db.session.add(restaurant)
    db.session.commit()
    return jsonify(restaurant.to_dict()), 201

@bp.route('/<int:id>', methods=['PUT'])
def update_restaurant(id):
    restaurant = Restaurant.query.get_or_404(id)
    data = request.get_json()
    for key in ['name', 'description', 'cuisine_type', 'address', 'phone', 'email', 'opening_hours']:
        if key in data:
            setattr(restaurant, key, data[key])
    db.session.commit()
    return jsonify(restaurant.to_dict())

@bp.route('/<int:id>', methods=['DELETE'])
def delete_restaurant(id):
    restaurant = Restaurant.query.get_or_404(id)
    db.session.delete(restaurant)
    db.session.commit()
    return '', 204

@bp.route('/<int:restaurant_id>/tables', methods=['GET'])
def get_tables(restaurant_id):
    tables = Table.query.filter_by(restaurant_id=restaurant_id).all()
    return jsonify([t.to_dict() for t in tables])

@bp.route('/<int:restaurant_id>/tables', methods=['POST'])
def create_table(restaurant_id):
    restaurant = Restaurant.query.get_or_404(restaurant_id)
    data = request.get_json()
    table = Table(
        restaurant_id=restaurant_id,
        table_number=data['table_number'],
        capacity=data['capacity'],
        location=data.get('location')
    )
    db.session.add(table)
    db.session.commit()
    return jsonify(table.to_dict()), 201