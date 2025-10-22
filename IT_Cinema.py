# Project ComPro68
from Cinema_System import *

def main():
    menu = "========= IT CINEMA =========\n"
    menu += "1. Sell tickets\n2. Manage movie information\n3. Manage member information\n4. Reports\n5. Exit the program\n"
    menu += ('='*29) + "\nEnter your choice : "
    while True:
        choice = input(menu)
        match choice:
            case '1':
                Sale_tickets()
                print()
            case '2':
                Manage_Movie()
                print()
            case '3':
                Manage_Member()
                print()
            case '4':
                Report_cinema()
                print()
            case '5':
                break
    print("Exit Program...") 


if __name__ == "__main__" :
   main()