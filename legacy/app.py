from flask import Flask, jsonify, request

from legacy.db import init_db
from legacy.schemas import ValidationError, validate_cancel_payload, validate_create_order_payload
from legacy.services.order_service import OrderService, OrderServiceError


def create_app() -> Flask:
    app = Flask(__name__)
    init_db()
    service = OrderService()

    @app.get("/health")
    def health():
        return jsonify({"ok": True, "service": "order-api"}), 200

    @app.post("/orders")
    def create_order():
        payload = request.get_json(silent=True) or {}
        try:
            validated = validate_create_order_payload(payload)
            result = service.create_order(validated)
            return jsonify(result), 201
        except ValidationError as exc:
            return jsonify({"error": str(exc)}), 400
        except OrderServiceError as exc:
            return jsonify({"error": str(exc)}), 400

    @app.get("/orders/<order_id>")
    def get_order(order_id: str):
        order = service.get_order(order_id)
        if order is None:
            return jsonify({"error": "order not found"}), 404
        return jsonify(order), 200

    @app.post("/orders/<order_id>/cancel")
    def cancel_order(order_id: str):
        payload = request.get_json(silent=True) or {}
        try:
            validated = validate_cancel_payload(payload)
            result = service.cancel_order(order_id, validated["reason"])
            if result is None:
                return jsonify({"error": "order not found"}), 404
            return jsonify(result), 200
        except ValidationError as exc:
            return jsonify({"error": str(exc)}), 400
        except OrderServiceError as exc:
            return jsonify({"error": str(exc)}), 400

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
