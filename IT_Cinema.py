# Project ComPro68
from Cinema_System import *

def main():
    menu = "====== IT CINEMA ======\n"
    menu += "1. ขายตั๋วภาพยนตร์\n2. จัดการข้อมูลภาพยนตร์\n3. จัดการข้อมูลสมาชิก\n4. ออกรายงาน (Reports)\n5. ออกจากโปรแกรม\n"
    menu += ('='*23) + "\nEnter your choice : "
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
    print("Exit Program.") 


if __name__ == "__main__" :
   main()