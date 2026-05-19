from flask import Blueprint, render_template, request, redirect, url_for
from models.billing import Billing
from models.reservation import Reservation
from models import db

billing_bp = Blueprint('billing', __name__)

@billing_bp.route('/billing')
def billing_list():
    billing = Billing.query.order_by(Billing.created_at.desc()).all()
    return render_template('billing/index.html', billing=billing)

@billing_bp.route('/billing/<int:id>/pay', methods=['POST'])
def billing_pay(id):
    bill = Billing.query.get_or_404(id)
    bill.payment_status = 'paid'
    bill.payment_date = db.func.now()
    db.session.commit()
    return redirect(url_for('billing.billing_list'))
