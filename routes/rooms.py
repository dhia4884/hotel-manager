from flask import Blueprint, render_template, request, redirect, url_for
from models.room import Room
from models import db

rooms_bp = Blueprint('rooms', __name__)

@rooms_bp.route('/rooms')
def rooms_list():
    rooms = Room.query.all()
    return render_template('rooms/index.html', rooms=rooms)

@rooms_bp.route('/rooms/new', methods=['GET', 'POST'])
def rooms_new():
    if request.method == 'POST':
        room = Room(
            room_number=request.form['room_number'],
            room_type=request.form['room_type'],
            price_per_night=float(request.form['price_per_night']),
            floor=int(request.form['floor']) if request.form.get('floor') else None,
            status=request.form.get('status', 'available'),
            description=request.form.get('description')
        )
        db.session.add(room)
        db.session.commit()
        return redirect(url_for('rooms.rooms_list'))
    return render_template('rooms/new.html')

@rooms_bp.route('/rooms/<int:id>/edit', methods=['GET', 'POST'])
def rooms_edit(id):
    room = Room.query.get_or_404(id)
    if request.method == 'POST':
        room.room_number = request.form['room_number']
        room.room_type = request.form['room_type']
        room.price_per_night = float(request.form['price_per_night'])
        room.floor = int(request.form['floor']) if request.form.get('floor') else None
        room.status = request.form.get('status', 'available')
        room.description = request.form.get('description')
        db.session.commit()
        return redirect(url_for('rooms.rooms_list'))
    return render_template('rooms/edit.html', room=room)

@rooms_bp.route('/rooms/<int:id>/delete', methods=['POST'])
def rooms_delete(id):
    room = Room.query.get_or_404(id)
    db.session.delete(room)
    db.session.commit()
    return redirect(url_for('rooms.rooms_list'))
