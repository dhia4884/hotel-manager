from flask import Blueprint, render_template

reports_bp = Blueprint('reports', __name__)

@reports_bp.route('/reports')
def reports_index():
    return render_template('reports/index.html')

@reports_bp.route('/reports/revenue')
def reports_revenue():
    return render_template('reports/revenue.html')

@reports_bp.route('/reports/occupancy')
def reports_occupancy():
    return render_template('reports/occupancy.html')
