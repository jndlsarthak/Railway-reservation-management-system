"""
Terminal-based Railway Management System
This is the CLI version. For web interface, run app.py
"""
from utils.auth import checking, checking_1, checking_2, checking_3
from utils.tickets import ticket_booking, ticket_checking, ticket_cancelling

logged_in_user = None

def menu():
    """Main menu for authentication"""
    print('\n' + '='*50)
    print('WELCOME TO ONLINE RAILWAY RESERVATION SYSTEM')
    print('='*50)
    
    while True:
        print('\n1. SIGN IN')
        print('2. SIGN UP')
        print('3. DELETE ACCOUNT')
        print('4. EXIT')
        
        try:
            ch1 = int(input('\nENTER YOUR CHOICE: '))
            
            if ch1 == 1:
                username = checking()
                if username:
                    logged_in_user = username
                    print(f'\nWELCOME, {username}!')
                    main_menu(username)
            elif ch1 == 2:
                if checking_1():
                    username = input("Enter your username to login: ")
                    logged_in_user = username
                    main_menu(username)
            elif ch1 == 3:
                checking_2()
            elif ch1 == 4:
                print('\nTHANK YOU FOR USING RAILWAY RESERVATION SYSTEM!')
                break
            else:
                print('INVALID CHOICE. Please enter 1-4.')
        except ValueError:
            print('INVALID INPUT. Please enter a number.')
        except KeyboardInterrupt:
            print('\n\nExiting...')
            break

def main_menu(username):
    """Main menu after login"""
    while True:
        print('\n' + '-'*50)
        print('1. TICKET BOOKING')
        print('2. TICKET CHECKING')
        print('3. TICKET CANCELLING')
        print('4. ACCOUNT DETAILS')
        print('5. LOG OUT')
        
        try:
            ch = int(input('\nEnter your choice: '))
            
            if ch == 1:
                ticket_booking(username)
            elif ch == 2:
                ticket_checking(username)
            elif ch == 3:
                ticket_cancelling(username)
            elif ch == 4:
                checking_3(username)
            elif ch == 5:
                print('\nLogged out successfully.')
                break
            else:
                print('INVALID CHOICE. Please enter 1-5.')
        except ValueError:
            print('INVALID INPUT. Please enter a number.')
        except KeyboardInterrupt:
            print('\n\nLogging out...')
            break

if __name__ == "__main__":
    menu()
