from flask import Blueprint, request, jsonify
from app.model.service import Service
from app.extensions import db

# Create a Blueprint for services with proper RESTful URL structure
service_bp = Blueprint('service', __name__, url_prefix='/api/v1/services')

# 🔹 GET all services
@service_bp.route('/', methods=['GET'])
def get_services():
    """Get all services from the database"""
    services = Service.query.all()
    
    if not services:
        return jsonify({
            "success": True,
            "message": "No services available. Please add one.",
            "services": []
        }), 200

    # Convert each service object into a dictionary
    data = [service.to_dict() for service in services]

    return jsonify({
        "success": True,
        "message": f"{len(data)} services found.",
        "services": data
    }), 200

# 🔹 GET single service by ID
@service_bp.route('/<int:service_id>', methods=['GET'])
def get_service(service_id):
    """Get a single service by ID"""
    service = Service.query.get(service_id)
    if not service:
        return jsonify({"success": False, "message": "Service not found"}), 404

    return jsonify({
        "success": True,
        "service": service.to_dict()
    }), 200

# 🔹 POST a new service
@service_bp.route('/', methods=['POST'])
def create_service():
    """Create a new service"""
    if not request.is_json:
        return jsonify({"success": False, "message": "Content-Type must be application/json"}), 400

    data = request.get_json()
    name = data.get("name")
    description = data.get("description", "")
    price = data.get("price")

    if not name or price is None:
        return jsonify({"success": False, "message": "Service name and price are required"}), 400

    # Check if service already exists
    existing_service = Service.query.filter_by(name=name).first()
    if existing_service:
        return jsonify({"success": False, "message": "Service already exists"}), 400

    try:
        new_service = Service(
            name=name,
            description=description,
            price=float(price)
        )
        db.session.add(new_service)
        db.session.commit()
        
        return jsonify({
            "success": True,
            "message": "Service created successfully",
            "service": new_service.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "message": str(e)}), 500

# 🔹 PUT: Update service by ID
@service_bp.route('/<int:service_id>', methods=['PUT'])
def update_service(service_id):
    """Update a service by ID"""
    service = Service.query.get(service_id)
    if not service:
        return jsonify({"success": False, "message": "Service not found"}), 404

    if not request.is_json:
        return jsonify({"success": False, "message": "Content-Type must be application/json"}), 400

    data = request.get_json()
    service.name = data.get("name", service.name)
    service.description = data.get("description", service.description)
    service.price = data.get("price", service.price)

    try:
        db.session.commit()
        return jsonify({
            "success": True,
            "message": "Service updated successfully",
            "service": service.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "message": str(e)}), 500

# 🔹 DELETE: Delete service by ID
@service_bp.route('/<int:service_id>', methods=['DELETE'])
def delete_service(service_id):
    """Delete a service by ID"""
    service = Service.query.get(service_id)
    if not service:
        return jsonify({"success": False, "message": "Service not found"}), 404

    try:
        db.session.delete(service)
        db.session.commit()
        return jsonify({
            "success": True,
            "message": "Service deleted successfully"
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "message": str(e)}), 500