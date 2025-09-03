from flask import Blueprint, request, jsonify
from app.extensions import db
from app.model.booking import Booking
from app.model.service_request import ServiceRequest
from app.model.contactMessage import ContactMessage
from app.model.service import Service
from sqlalchemy import func, desc
from datetime import datetime, timedelta

# Create blueprint for dashboard
dashboard_bp = Blueprint('dashboard', __name__, url_prefix='/api/v1/dashboard')

# --- API: Dashboard Overview Statistics ---
@dashboard_bp.route('/stats', methods=['GET'])
def get_dashboard_stats():
    try:
        # Basic counts
        total_bookings = Booking.query.count()
        total_services = Service.query.count()
        total_contacts = ContactMessage.query.count()

        # Recent counts (this week)
        week_ago = datetime.utcnow().date() - timedelta(days=7)
        recent_bookings = Booking.query.filter(
            func.date(Booking.created_at) >= week_ago
        ).count()

        return jsonify({
            'success': True,
            'stats': {
                'totals': {
                    'bookings': total_bookings,
                    'services': total_services,
                    'contacts': total_contacts
                },
                'recent': {
                    'bookings_this_week': recent_bookings
                }
            },
            'last_updated': datetime.utcnow().isoformat()
        }), 200

    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# --- API: Recent Activities Feed ---
@dashboard_bp.route('/recent-activity', methods=['GET'])
def get_recent_activity():
    try:
        # Get recent bookings
        recent_bookings = Booking.query.order_by(desc(Booking.created_at)).limit(10).all()
        
        # Format activities
        activities = []
        for booking in recent_bookings:
            activities.append({
                'type': 'booking',
                'id': booking.booking_id,
                'title': f'New booking from {booking.client_name}',
                'description': f'Service: {booking.service.name if booking.service else "Unknown"}',
                'status': booking.status,
                'created_at': booking.created_at.isoformat(),
                'priority': 'high' if booking.status == 'pending' else 'medium'
            })

        return jsonify({
            'success': True,
            'activities': activities,
            'last_updated': datetime.utcnow().isoformat()
        }), 200

    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
