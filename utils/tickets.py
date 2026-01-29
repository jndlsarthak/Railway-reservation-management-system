from utils.database import execute_query
from datetime import datetime

def book_ticket(username, name, phno, age, gender, from_station, to_station, date_str):
    """Book a ticket for a user"""
    try:
        # Parse date
        date_obj = datetime.strptime(date_str, "%Y-%m-%d").date()
        
        query = """INSERT INTO railway (user_name, name, phno, age, gender, from_f, to_t, date_d) 
                   VALUES (%s, %s, %s, %s, %s, %s, %s, %s)"""
        result = execute_query(query, (username, name, phno, age, gender, from_station, to_station, date_obj))
        
        if result:
            # Get the ticket ID
            get_id_query = "SELECT ticket_id FROM railway WHERE user_name = %s AND phno = %s AND date_d = %s ORDER BY ticket_id DESC LIMIT 1"
            ticket_data = execute_query(get_id_query, (username, phno, date_obj), fetch=True)
            if ticket_data:
                return True, ticket_data[0][0]
        return False, None
    except ValueError:
        return False, "Invalid date format. Use YYYY-MM-DD"
    except Exception as e:
        return False, str(e)

def get_ticket_by_id(ticket_id, username=None):
    """Get ticket details by ticket ID"""
    if username:
        query = "SELECT * FROM railway WHERE ticket_id = %s AND user_name = %s"
        result = execute_query(query, (ticket_id, username), fetch=True)
    else:
        query = "SELECT * FROM railway WHERE ticket_id = %s"
        result = execute_query(query, (ticket_id,), fetch=True)
    
    if result and len(result) > 0:
        ticket = result[0]
        return {
            'ticket_id': ticket[0],
            'username': ticket[1],
            'name': ticket[2],
            'phno': ticket[3],
            'age': ticket[4],
            'gender': ticket[5],
            'from_station': ticket[6],
            'to_station': ticket[7],
            'date': ticket[8],
            'created_at': ticket[9]
        }
    return None

def get_tickets_by_phone(phno, username=None):
    """Get tickets by phone number"""
    if username:
        query = "SELECT * FROM railway WHERE phno = %s AND user_name = %s ORDER BY date_d DESC"
        result = execute_query(query, (phno, username), fetch=True)
    else:
        query = "SELECT * FROM railway WHERE phno = %s ORDER BY date_d DESC"
        result = execute_query(query, (phno,), fetch=True)
    
    tickets = []
    if result:
        for ticket in result:
            tickets.append({
                'ticket_id': ticket[0],
                'username': ticket[1],
                'name': ticket[2],
                'phno': ticket[3],
                'age': ticket[4],
                'gender': ticket[5],
                'from_station': ticket[6],
                'to_station': ticket[7],
                'date': ticket[8],
                'created_at': ticket[9]
            })
    return tickets

def get_user_tickets(username):
    """Get all tickets for a user"""
    query = "SELECT * FROM railway WHERE user_name = %s ORDER BY date_d DESC"
    result = execute_query(query, (username,), fetch=True)
    
    tickets = []
    if result:
        for ticket in result:
            tickets.append({
                'ticket_id': ticket[0],
                'username': ticket[1],
                'name': ticket[2],
                'phno': ticket[3],
                'age': ticket[4],
                'gender': ticket[5],
                'from_station': ticket[6],
                'to_station': ticket[7],
                'date': ticket[8],
                'created_at': ticket[9]
            })
    return tickets

def cancel_ticket(ticket_id, username):
    """Cancel a ticket (only if it belongs to the user)"""
    query = "DELETE FROM railway WHERE ticket_id = %s AND user_name = %s"
    result = execute_query(query, (ticket_id, username))
    
    if result:
        return True, "Ticket cancelled successfully"
    return False, "Ticket not found or you don't have permission to cancel it"

# Terminal version functions for backward compatibility
def ticket_booking(username):
    """Terminal version ticket booking"""
    name = input('Enter passenger name: ')
    phno = input('Enter phone number: ')
    age = input('Enter age: ')
    print('M=MALE\nF=FEMALE\nN=NOT TO MENTION')
    gender = input('Enter gender: ').upper()
    from_station = input('Enter starting point: ')
    to_station = input('Enter destination: ')
    date_str = input('Enter date (YYYY-MM-DD): ')
    
    success, result = book_ticket(username, name, phno, age, gender, from_station, to_station, date_str)
    if success:
        print(f'BOOKED SUCCESSFULLY! Ticket ID: {result}')
    else:
        print(f'Booking failed: {result}')

def ticket_checking(username):
    """Terminal version ticket checking"""
    print('1. Search by phone number')
    print('2. View all my tickets')
    ch = input("Enter your choice: ")
    
    if ch == '1':
        phno = input('Enter phone number: ')
        tickets = get_tickets_by_phone(phno, username)
        if tickets:
            for ticket in tickets:
                print(f"\nTicket ID: {ticket['ticket_id']}")
                print(f"Name: {ticket['name']}")
                print(f"Phone: {ticket['phno']}")
                print(f"Age: {ticket['age']}")
                print(f"Gender: {ticket['gender']}")
                print(f"From: {ticket['from_station']}")
                print(f"To: {ticket['to_station']}")
                print(f"Date: {ticket['date']}")
        else:
            print('No tickets found')
    elif ch == '2':
        tickets = get_user_tickets(username)
        if tickets:
            for ticket in tickets:
                print(f"\nTicket ID: {ticket['ticket_id']}")
                print(f"Name: {ticket['name']}")
                print(f"From: {ticket['from_station']} To: {ticket['to_station']}")
                print(f"Date: {ticket['date']}")
        else:
            print('No tickets found')

def ticket_cancelling(username):
    """Terminal version ticket cancellation"""
    ticket_id = input('Enter ticket ID to cancel: ')
    try:
        ticket_id = int(ticket_id)
        success, message = cancel_ticket(ticket_id, username)
        print(message)
    except ValueError:
        print('Invalid ticket ID')