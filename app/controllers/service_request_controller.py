# ...existing code...
from flask import Blueprint, request, jsonify
from app.extensions import db
from app.model.service_request import ServiceRequest
from flask import Blueprint
service_request_bp = Blueprint("service_request", __name__, url_prefix="/api/v1/service-requests")
@service_request_bp.route('/service-requests', methods=['POST'])
def create_service_request():
    data = request.get_json()
    try:
        new_request = ServiceRequest(
            serviceRequestId=data.get('serviceRequestId'),
            userId=data.get('userId'),
            service_id=data.get('service_id'),
            price=data.get('price'),  # Accept price from request
            additionalDetails=data.get('additionalDetails')
        )
        db.session.add(new_request)
        db.session.commit()
        return jsonify({"message": "Service request created successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@service_request_bp.route('/service-requests', methods=['GET'])
def get_all_service_requests():
    requests = ServiceRequest.query.all()
    result = []
    for r in requests:
        result.append({
            "serviceRequestId": r.serviceRequestId,
            "userId": r.userId,
            "service_id": r.service_id,
            "price": r.price,  # Return price
            "additionalDetails": r.additionalDetails,
            "created_at": r.created_at,
            "updated_at": r.updated_at
        })
    return jsonify(result), 200

@service_request_bp.route('/service-requests/<int:req_id>', methods=['GET'])
def get_service_request(req_id):
    r = ServiceRequest.query.get(req_id)
    if not r:
        return jsonify({"error": "Service request not found"}), 404

    return jsonify({
        "serviceRequestId": r.serviceRequestId,
        "userId": r.userId,
        "service_id": r.service_id,
        "price": r.price,  # Return price
        "additionalDetails": r.additionalDetails,
        "created_at": r.created_at,
        "updated_at": r.updated_at
    }), 200

@service_request_bp.route('/service-requests/<int:req_id>', methods=['PUT'])
def update_service_request(req_id):
    r = ServiceRequest.query.get(req_id)
    if not r:
        return jsonify({"error": "Service request not found"}), 404

    data = request.get_json()
    r.userId = data.get('userId', r.userId)
    r.service_id = data.get('service_id', r.service_id)
    r.price = data.get('price', r.price)  # Update price if provided
    r.additionalDetails = data.get('additionalDetails', r.additionalDetails)
    db.session.commit()

    return jsonify({"message": "Service request updated successfully"}), 200