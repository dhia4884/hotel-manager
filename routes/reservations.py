from flask import Blueprint, render_template, request, redirect, url_for
from models.reservation import Reservation
from models.guest import Guest
from models.room import Room
from models import db
from datetime import datetime

reservations_bp = Blueprint('reservations', __name__)

@reservations_bp.route('/reservations')
def reservations_list():
    reservations = Reservation.query.order_by(Reservation.check_in.desc()).all()
    return render_template('reservations/index.html', reservations=reservations)

@reservations_bp.route('/reservations/new', methods=['GET', 'POST'])
def reservations_new():
    if request.method == 'POST':
        guest = Guest(
            first_name=request.form['first_name'],
            last_name=request.form['last_name'],
            email=request.form.get('email'),
            phone=request.form.get('phone'),
            nationality=request.form.get('nationality'),
            document_type=request.form.get('document_type'),
            document_number=request.form.get('document_number')
        )
        db.session.add(guest)
        db.session.flush()
        
        reservation = Reservation(
            guest_id=guest.id,
            room_id=int(request.form['room_id']),
            check_in=datetime.strptime(request.form['check_in'], '%Y-%m-%d').date(),
            check_out=datetime.strptime(request.form['check_out'], '%Y-%m-%d').date(),
            adults=int(request.form['adults']),
            children=int(request.form.get('children', 0)),
            total_price=float(request.form['total_price']),
            notes=request.form.get('notes')
        )
        db.session.add(reservation)
        db.session.commit()
        return redirect(url_for('reservations.reservations_list'))
    
    rooms = Room.query.filter_by(status='available').all()
    return render_template('reservations/new.html', rooms=rooms)

@reservations_bp.route('/reservations/<int:id>/checkin', methods=['POST'])
def reservations_checkin(id):
    reservation = Reservation.query.get_or_404(id)
    reservation.status = 'checked_in'
    room = Room.query.get(reservation.room_id)
    room.status = 'occupied'
    db.session.commit()
    return redirect(url_for('reservations.reservations_list'))

@reservations_bp.route('/reservations/<int:id>/checkout', methods=['POST'])
def reservations_checkout(id):
    reservation = Reservation.query.get_or_404(id)
    reservation.status = 'checked_out'
    room = Room.query.get(reservation.room_id)
    room.status = 'cleaning'
    db.session.commit()
    return redirect(url_for('reservations.reservations_list'))

@reservations_bp.route('/reservations/<int:id>/edit', methods=['GET', 'POST'])
def reservations_edit(id):
    reservation = Reservation.query.get_or_404(id)
    if request.method == 'POST':
        reservation.room_id = int(request.form['room_id'])
        reservation.check_in = datetime.strptime(request.form['check_in'], '%Y-%m-%d').date()
        reservation.check_out = datetime.strptime(request.form['check_out'], '%Y-%m-%d').date()
        reservation.adults = int(request.form['adults'])
        reservation.children = int(request.form.get('children', 0))
        reservation.total_price = float(request.form['total_price'])
        reservation.notes = request.form.get('notes')
        
        # Update guest information
        reservation.guest.first_name = request.form['first_name']
        reservation.guest.last_name = request.form['last_name']
        reservation.guest.email = request.form.get('email')
        reservation.guest.phone = request.form.get('phone')
        reservation.guest.nationality = request.form.get('nationality')
        reservation.guest.document_type = request.form.get('document_type')
        reservation.guest.document_number = request.form.get('document_number')
        
        db.session.commit()
        return redirect(url_for('reservations.reservations_list'))
    
    rooms = Room.query.all()
    return render_template('reservations/edit.html', reservation=reservation, rooms=rooms)

@reservations_bp.route('/reservations/<int:id>/delete', methods=['POST'])
def reservations_delete(id):
    reservation = Reservation.query.get_or_404(id)
    # If reservation is checked in, free up the room
    if reservation.status == 'checked_in':
        room = Room.query.get(reservation.room_id)
        room.status = 'cleaning'
    db.session.delete(reservation)
    db.session.commit()
    return redirect(url_for('reservations.reservations_list'))
