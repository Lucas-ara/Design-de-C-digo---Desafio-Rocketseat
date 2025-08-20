from flask import Blueprint, request, jsonify
from src.calculators.calculator4 import Calculator4


calc_routes_bp = Blueprint('calc_routes', __name__)

@calc_routes_bp.route('/calculator4', methods=["POST"])

def calculator_4():
    calc = Calculator4()
    response = calc.calculate(request)
    return jsonify(response), 200








