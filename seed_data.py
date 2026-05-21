from app import create_app
from models import db
from models.room import Room
from models.guest import Guest
from models.reservation import Reservation
from models.billing import Billing
from datetime import datetime, date, timedelta

app = create_app()

with app.app_context():
    # Clear existing data
    db.drop_all()
    db.create_all()
    
    # Add sample rooms with Algerian context
    rooms_data = [
        {'room_number': '101', 'room_type': 'single', 'price_per_night': 5000, 'floor': 1, 'status': 'available', 'description': 'Chambre simple avec vue sur la ville'},
        {'room_number': '102', 'room_type': 'double', 'price_per_night': 8000, 'floor': 1, 'status': 'available', 'description': 'Chambre double avec balcon'},
        {'room_number': '103', 'room_type': 'suite', 'price_per_night': 15000, 'floor': 2, 'status': 'available', 'description': 'Suite luxueuse avec salon séparé'},
        {'room_number': '104', 'room_type': 'deluxe', 'price_per_night': 12000, 'floor': 2, 'status': 'occupied', 'description': 'Chambre deluxe avec vue sur la mer'},
        {'room_number': '201', 'room_type': 'single', 'price_per_night': 5500, 'floor': 2, 'status': 'available', 'description': 'Chambre simple calme'},
        {'room_number': '202', 'room_type': 'double', 'price_per_night': 8500, 'floor': 2, 'status': 'available', 'description': 'Chambre double spacieuse'},
        {'room_number': '203', 'room_type': 'suite', 'price_per_night': 18000, 'floor': 3, 'status': 'maintenance', 'description': 'Suite présidentielle'},
        {'room_number': '204', 'room_type': 'deluxe', 'price_per_night': 13000, 'floor': 3, 'status': 'available', 'description': 'Chambre deluxe avec terrasse'},
        {'room_number': '301', 'room_type': 'single', 'price_per_night': 6000, 'floor': 3, 'status': 'available', 'description': 'Chambre simple moderne'},
        {'room_number': '302', 'room_type': 'double', 'price_per_night': 9000, 'floor': 3, 'status': 'available', 'description': 'Chambre double avec vue panoramique'},
    ]
    
    rooms = []
    for room_data in rooms_data:
        room = Room(**room_data)
        db.session.add(room)
        rooms.append(room)
    
    db.session.commit()
    
    # Add sample guests with Algerian names (in French)
    guests_data = [
        {
            'first_name': 'Ahmed',
            'last_name': 'Benali',
            'email': 'ahmed.benali@email.com',
            'phone': '+213 555 123 456',
            'nationality': 'Algérienne',
            'document_type': 'Carte d\'identité',
            'document_number': '1234567890123456'
        },
        {
            'first_name': 'Fatima',
            'last_name': 'Zerhouni',
            'email': 'fatima.zerhouni@email.com',
            'phone': '+213 555 234 567',
            'nationality': 'Algérienne',
            'document_type': 'Passeport',
            'document_number': '12AB34567'
        },
        {
            'first_name': 'Mohamed',
            'last_name': 'Kadi',
            'email': 'mohamed.kadi@email.com',
            'phone': '+213 555 345 678',
            'nationality': 'Algérienne',
            'document_type': 'Carte d\'identité',
            'document_number': '9876543210987654'
        },
        {
            'first_name': 'Amina',
            'last_name': 'Boudiaf',
            'email': 'amina.boudiaf@email.com',
            'phone': '+213 555 456 789',
            'nationality': 'Algérienne',
            'document_type': 'Passeport',
            'document_number': '34CD56789'
        },
        {
            'first_name': 'Karim',
            'last_name': 'Slimani',
            'email': 'karim.slimani@email.com',
            'phone': '+213 555 567 890',
            'nationality': 'Algérienne',
            'document_type': 'Carte d\'identité',
            'document_number': '5678901234567890'
        }
    ]
    
    guests = []
    for guest_data in guests_data:
        guest = Guest(**guest_data)
        db.session.add(guest)
        guests.append(guest)
    
    db.session.commit()
    
    # Add sample reservations
    today = date.today()
    reservations_data = [
        {
            'guest_id': guests[0].id,
            'room_id': rooms[3].id,  # Room 104 (deluxe)
            'check_in': today - timedelta(days=2),
            'check_out': today + timedelta(days=3),
            'adults': 2,
            'children': 0,
            'total_price': 40000,
            'status': 'checked_in',
            'notes': 'Client VIP'
        },
        {
            'guest_id': guests[1].id,
            'room_id': rooms[0].id,  # Room 101 (single)
            'check_in': today + timedelta(days=5),
            'check_out': today + timedelta(days=7),
            'adults': 1,
            'children': 0,
            'total_price': 10000,
            'status': 'confirmed',
            'notes': 'Réservation pour voyage d\'affaires'
        },
        {
            'guest_id': guests[2].id,
            'room_id': rooms[2].id,  # Room 103 (suite)
            'check_in': today + timedelta(days=10),
            'check_out': today + timedelta(days=15),
            'adults': 2,
            'children': 1,
            'total_price': 75000,
            'status': 'confirmed',
            'notes': 'Séjour familial'
        },
        {
            'guest_id': guests[3].id,
            'room_id': rooms[1].id,  # Room 102 (double)
            'check_in': today - timedelta(days=5),
            'check_out': today - timedelta(days=2),
            'adults': 2,
            'children': 0,
            'total_price': 24000,
            'status': 'checked_out',
            'notes': 'Client satisfait'
        },
        {
            'guest_id': guests[4].id,
            'room_id': rooms[4].id,  # Room 201 (single)
            'check_in': today + timedelta(days=1),
            'check_out': today + timedelta(days=4),
            'adults': 1,
            'children': 0,
            'total_price': 15000,
            'status': 'confirmed',
            'notes': 'Arrivée demain'
        }
    ]
    
    reservations = []
    for res_data in reservations_data:
        reservation = Reservation(**res_data)
        db.session.add(reservation)
        reservations.append(reservation)
    
    db.session.commit()
    
    # Add sample billing records
    billing_data = [
        {
            'reservation_id': reservations[0].id,
            'amount': 40000,
            'payment_method': 'Carte bancaire',
            'payment_status': 'pending',
            'payment_date': None,
            'notes': 'Paiement à l\'arrivée'
        },
        {
            'reservation_id': reservations[1].id,
            'amount': 10000,
            'payment_method': 'Espèces',
            'payment_status': 'paid',
            'payment_date': today,
            'notes': 'Acompte versé'
        },
        {
            'reservation_id': reservations[2].id,
            'amount': 75000,
            'payment_method': 'Virement bancaire',
            'payment_status': 'pending',
            'payment_date': None,
            'notes': 'Paiement en attente'
        },
        {
            'reservation_id': reservations[3].id,
            'amount': 24000,
            'payment_method': 'Carte bancaire',
            'payment_status': 'paid',
            'payment_date': today - timedelta(days=2),
            'notes': 'Paiement complet'
        },
        {
            'reservation_id': reservations[4].id,
            'amount': 15000,
            'payment_method': 'Espèces',
            'payment_status': 'pending',
            'payment_date': None,
            'notes': 'Paiement à l\'arrivée'
        }
    ]
    
    for bill_data in billing_data:
        bill = Billing(**bill_data)
        db.session.add(bill)
    
    db.session.commit()
    
    print("✅ Données de démonstration ajoutées avec succès!")
    print(f"   - {len(rooms)} chambres créées")
    print(f"   - {len(guests)} clients ajoutés")
    print(f"   - {len(reservations)} réservations créées")
    print(f"   - {len(billing_data)} factures générées")
