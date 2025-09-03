# backend/app/controllers/booking_controller.py

from flask import Blueprint, request, jsonify
from app.extensions import db
from app.model.booking import Booking
from app.model.service import Service
from datetime import datetime
import random
import string

# Create blueprint
booking_bp = Blueprint('booking', __name__, url_prefix="/api/v1/bookings")
# booking_bp = Blueprint('booking', __name__, url_prefix="/v1/bookings")

# Utility: Generate a random 6-character verification code
def generate_verification_code():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))

# --- API: Create booking ---
@booking_bp.route('/create', methods=['POST'])
def create_booking():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'success': False, 'message': 'No JSON payload received'}), 400

        # Extract fields
        client_name = data.get('client_name')
        phone = data.get('phone')
        email = data.get('email')
        service_name = data.get('service')
        preferred_date = data.get('preferred_date')  # optional
        message = data.get('message', '')

        # Validate required fields
        if not all([client_name, phone, email, service_name]):
            return jsonify({'success': False, 'message': 'Missing required fields'}), 400

        # Find service by name
        service = Service.query.filter_by(name=service_name).first()
        if not service:
            return jsonify({'success': False, 'message': f'Service "{service_name}" not found'}), 400

        # Combine contact info
        client_contact = f"Phone: {phone} | Email: {email}"
        if message:
            client_contact += f" | Message: {message}"

        # Handle date
        if preferred_date:
            try:
                preferred_date_obj = datetime.strptime(preferred_date, '%Y-%m-%d').date()
            except ValueError:
                return jsonify({'success': False, 'message': 'preferred_date must be YYYY-MM-DD'}), 400
        else:
            preferred_date_obj = datetime.utcnow().date()

        # Create booking
        booking = Booking(
            service_id=service.id,                # required!
            client_name=client_name,
            client_contact=client_contact,
            preferred_date=preferred_date_obj,
            status="pending",
            verification_code=''.join(random.choices(string.ascii_uppercase + string.digits, k=6)),  # generate code
            is_verified=False
        )

        db.session.add(booking)
        db.session.commit()

        return jsonify({
            'success': True,
            'message': 'Booking created successfully!',
            'booking_id': booking.booking_id,
            'verification_code': booking.verification_code,
            'service': service.name
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500

# --- API: Get all bookings (for dashboard) ---
@booking_bp.route('/', methods=['GET'])
def get_all_bookings():
    try:
        bookings = Booking.query.order_by(Booking.created_at.desc()).all()
        return jsonify({
            'success': True,
            'bookings': [booking.to_dict() for booking in bookings],
            'total': len(bookings)
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# --- API: Update booking status ---
@booking_bp.route('/<int:booking_id>/status', methods=['PUT'])
def update_booking_status(booking_id):
    try:
        data = request.get_json()
        if not data or 'status' not in data:
            return jsonify({'success': False, 'message': 'Status is required'}), 400

        booking = Booking.query.get(booking_id)
        if not booking:
            return jsonify({'success': False, 'message': 'Booking not found'}), 404

        # Validate status
        valid_statuses = ['pending', 'confirmed', 'in_progress', 'completed', 'cancelled']
        if data['status'] not in valid_statuses:
            return jsonify({'success': False, 'message': f'Invalid status. Must be one of: {valid_statuses}'}), 400

        booking.status = data['status']
        booking.updated_at = datetime.utcnow()
        db.session.commit()

        return jsonify({
            'success': True,
            'message': 'Booking status updated successfully',
            'booking': booking.to_dict()
        }), 200

    except Exception as e:
        db.session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 500
