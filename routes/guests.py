from flask import Blueprint, render_template, request, redirect, url_for
from models.guest import Guest
from models import db

guests_bp = Blueprint('guests', __name__)

@guests_bp.route('/guests')
def guests_list():
    guests = Guest.query.order_by(Guest.last_name).all()
    return render_template('guests/index.html', guests=guests)

@guests_bp.route('/guests/<int:id>')
def guests_detail(id):
    guest = Guest.query.get_or_404(id)
    return render_template('guests/detail.html', guest=guest)
