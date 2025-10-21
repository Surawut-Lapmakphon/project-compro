import datetime
import os
#===========================================================================Sales========================================================================================================

def Sale_tickets(): # Main Functions
    try:
        with open('IT_Cinema_Sales.txt','r',encoding='utf-8') as All_Sales: #ถ้าเจอไฟล์
            lines = All_Sales.readlines()
            if not lines:
                sale_code = "S0001"
            else:
                last_line = lines[-1].strip()
                last_sale_code = last_line.split(',')[0]
                last_num = int(last_sale_code[1:])
                new_num = last_num + 1
                sale_code = f"S{new_num:0>4}"
    except FileNotFoundError: #ถ้าไม่เจอไฟล์
        sale_code = "S0001"
    finally :
        show_all_movies(load_movies("Movie_Data.txt"))
        while True: #ป้อนข้อมูลผู้ใช้ตรวจสอบความแน่ใจ
            choose_movie = input("Enter the movie you want (MV-0000) : MV-")
            if len(choose_movie) == 4 : break
            else : print("Try again, enter only 4 numbers.\n")
        R_U_Member = input("Are you a member (Y-yes / N-no) : ")
        if R_U_Member == 'Y' or 'YES': #หาข้อมูลสมาชิก
                    while True: #ป้อนข้อมูลผู้ใช้ตรวจสอบความแน่ใจ
                        while True:
                            Member = input("Enter member Code (MEM-0000): MEM-")
                            if len(Member) == 4 : break
                            else : print("Try again, enter only 4 numbers.\n")
                        Search_Member('IT_Cinema_Member.txt',Member)
                        confirm = input("Is this your member information (Y-yes / N-no) : ").strip().upper()
                        if confirm == 'Y' or 'YES': break                   
        else : Member = '' #ไม่ได้เป็นสมาชิก
        sit_total_many_price = check_the_showtimes()
        Discounts_Ntotal_levels = Member_privileges(sit_total_many_price[1],Member)
        receipt = f"{'receipt':^70}\n{'='*70}\n"
        # receipt += f"{""}"



def check_the_showtimes(): #เลือกรอบฉาย ประเภทที่นั่ง และ จำนวนที่นั่ง
    sit = "|     180.00 |   250.00 |        540.00 |"
    menu_sit = f"+{'='*84}+\n|No.|  showtimes |    Audio    |  Subtitles  |  Standard  | Recliner | Couple's Seat |\n+{'='*84}+\n"
    menu_sit += f"| 1 |  09:00 AM. |    Thai     |    None     {sit}\n| 2 |  01:00 PM. |   English   |    Thai     {sit}\n"
    menu_sit += f"| 3 |  05:00 PM. |    Thai     |   English   {sit}\n| 4 |  09:00 PM. |   English   |   English   {sit}\n+{'='*84}+\n"
    print(menu_sit)
    while True:
        choose_showtime = input("Choose the showtime you want : ")
        if choose_showtime in ('1','2','3','4'): break
        else : print("Try again, enter only one number")
    while True:
        choose_sit = input("Enter your preferred seat ( STD / RCL / CPL ) : ").strip().upper()
        if choose_sit  in ('STD','RCL','CPL'): 
            if choose_sit == 'STD' : price = 180
            elif choose_sit == 'RCL' : price = 250
            elif choose_sit == 'CPL' : price = 540
            break
        else : print("Try using these words again( STD / RCL / CPL )")
    many_sit = input("How many seats do you want to buy : ")
    total = int(many_sit) * price
    return [choose_showtime,total,many_sit,choose_sit]    

def Member_privileges(total,Member):
    All_Member_information = []
    All_new = ''
    with open('IT_Cinema_Member.txt','r',encoding='utf-8') as All_member: #อ่านข้อมูลมาเก็บไว้
        for line in All_member:
            All_Member_information.append(line.strip('\n').split(','))
    for line in All_Member_information:
        if Member in line[0][3:] :
            if int(line[4]) >= 3000 : # ตรวจระดับสมาชิก
                Type_mem = 'VVIP'
                Discounts = 20
            elif int(line[4]) >= 1500 :
                Type_mem = 'VIP'
                Discounts = 15
            else :
                Type_mem = 'Member'
                Discounts = 5
            break
    new_total = total * (1-(Discounts/100))
    add_point = new_total // 20
    with open('IT_Cinema_Member.txt','w',encoding='utf-8') as All_member:
        for line in All_Member_information:
            if Member in line[0][3:] :
                line[4] += add_point
            All_new += f"MEM{line[0][3:]},{line[1]},{line[2]},{line[3]},{line[4]}\n"
        All_member.write(All_new)
    return [Discounts,new_total,Type_mem]

            
    
#=============================================================Manage_Movie================================================================================================================
def Manage_Movie(): # Main Functions
    print()
    menu = "====== Manage Movie ======\n"
    menu += f"1. Add New Movie\n2. Edit Movie\n3. Delete Movie\n4. Show All Movies\n5. Save to File\n6. Back to Main Menu\n"
    menu += ("="*30) + "\nEnter your choice : "
    
    filename = "Movie_Data.txt"  # ชื่อไฟล์ที่เก็บข้อมูลหนัง
    movies = load_movies(filename)  # โหลดข้อมูลจากไฟล์ (ถ้ามี)
    print()

    while True:
        choice = input(menu).strip()
        match choice:
            case '1':
                add_movie(movies)
            case '2':
                edit_movie(movies)
            case '3':
                delete_movie(movies)
            case '4':
                show_all_movies(movies)
            case '5':
                save_movies(filename, movies)
                print("Data has been saved to file. !")  # บันทึกข้อมูลลงไฟล์เรียบร้อยแล้ว
            case '6':
                save_movies(filename, movies)
                print("⬅ Back to Main...")
                break
            case _:
                print("Please type again. (1-6) ")
# ========================================= ฟังก์ชันย่อย ========================================
def load_movies(filename):
    # """โหลดข้อมูลภาพยนตร์จากไฟล์ (ถ้ามีอยู่)"""
    movies = []
    if os.path.exists(filename):  # ตรวจสอบว่าไฟล์มีอยู่ไหม
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                data = line.strip().split(',')
                if len(data) == 5:
                    movies.append({
                        'id': data[0],
                        'title': data[1],
                        'genre': data[2],
                        'duration': data[3],
                        'release_date': data[4]
                    })
    return movies


def add_movie(movies):
    # """เพิ่มข้อมูลภาพยนตร์ใหม่"""
    print("\n--- Add New Movie ---")

    # สร้างรหัสอัตโนมัติ เช่น MV001, MV002 ...
    if movies:
        # แปลงทุก ID เป็นตัวเลข แล้วเอาสูงสุด
        last_num = max(int(m['id'][2:]) for m in movies)
        last_id = last_num + 1
    else:
        last_id = 1

    movie_id = f"MV{last_id:04}" 

    # รับข้อมูลจากผู้ใช้
    title = input("Movie Name : ").strip().title()
    genre = input("Movie Genre : ").strip().title()
    duration = input("Duration (Hours ,Minute) : ").strip()
    release_date = input("Release date (YYYY-MM-DD) : ").strip()

    # เพิ่มข้อมูลใหม่ลงในรายการ
    movies.append({
        'id': movie_id,
        'title': title,
        'genre': genre,
        'duration': duration,  # ระยะเวลา
        'release_date': release_date
    })

    print(f"Add this movie '{title}' finished!\n")


def edit_movie(movies):
    # """แก้ไขข้อมูลภาพยนตร์"""
    if not movies:
        print("ยังไม่มีข้อมูลภาพยนตร์ให้แก้ไข")
        return

    show_all_movies(movies)
    movie_id = input("\nEnter member Code (MV0001): ").strip().upper()

    for movie in movies:
        if movie['id'] == movie_id:
            print(f"\n--- Editing {movie['title']} ---")

            # ถ้าไม่กรอกจะคงค่าเดิมไว้
            new_title = input(f"Movie Name  [{movie['title']}] : ").strip()
            new_genre = input(f"Movie Genre [{movie['genre']}] : ").strip()
            new_duration = input(f"Duration (Hours ,Minute) [{movie['duration']}] : ").strip()
            new_release = input(f"Release date (ํYYYY-MM-DD) [{movie['release_date']}] : ").strip()

            # แก้ไขข้อมูล
            if new_title: movie['title'] = new_title # ชื่อเรื่อง
            if new_genre: movie['genre'] = new_genre # แนว
            if new_duration: movie['duration'] = new_duration # ความยาวของเวลา
            if new_release: movie['release_date'] = new_release #  เวลาเข้าฉาย
 
            print("Info edited !") # แก้ไขข้อมูลแล้ว!
            return

    print("This movie code was not found.") # ไม่พบรหัสภาพยนต์นี้



def delete_movie(movies):
    # """ลบข้อมูลภาพยนตร์"""
    if not movies:
        print("No movie to delete.")
        return

    show_all_movies(movies)
    movie_id = input("Enter the Movie ID you want to delete (MV0001) : ").strip().upper()

    for movie in movies:
        if movie['id'] == movie_id:
            movies.remove(movie)
            print(f"Delete a movie '{movie['title']}' finished!")
            return

    print("Movie ID not found.")


def show_all_movies(movies):
    # """แสดงรายการภาพยนตร์ทั้งหมด"""
    if not movies:
        print("No movie data available.")   # ยังไม่มีข้อมูลภาพยนตร์ในระบบ 
        return

    print(f"\n"+ "="* 100) #Menu ของหน้า
    print(("|") + f"{' MOVIE LIST ':^98}"+ ("|"))
    print(f"="* 100)
    print(f"{'| ID':<11}| {'TITLE':^25} | {'GENRE':^22} | {'DURATION' :^17} | {'RELEASE DATE':^8} |")
    print("-" * 100)

    for movie in movies:
        print(f"| {movie['id']:<8} | {movie['title']:<25} | {movie['genre']:<22} | {movie['duration']:<14} | {movie['release_date']:<12} |")

    print("=" * 100 + "\n")


def save_movies(filename, movies):
    # """บันทึกข้อมูลภาพยนตร์ทั้งหมดลงไฟล์"""
    confirm = input("Are you sure to overwrite file? (Y/N) : ").strip().lower()
    if confirm not in ('y', 'yes'):
        print("Cancelled save.\n")
        return
    try:
        with open(filename, 'w', encoding='utf-8') as file:
            for movie in movies:
                line = f"{movie['id']},{movie['title']},{movie['genre']},{movie['duration']},{movie['release_date']}\n"
                file.write(line)
        print("Data has been saved successfully.")
    except Exception as e:
        print(f" Error saving file : {e}")


#=========================================================================Manage_Member====================================================================================

def Manage_Member(): # Main Functions
    print()
    menu = "====== Manage member ======\n"
    menu += "1. Add New Member\n2. Edit Member\n3. Search Member\n4. Delete member\n5. Show all Member\n6. main menu\n"
    menu += ("="*27) + "\nEnter your choice : "
    while True:
        choice = input(menu)
        match choice:
            case '1':
                New_member('IT_Cinema_Member.txt')
                print()
            case '2':
                Edit_Member('IT_Cinema_Member.txt')
                print()
            case '3':
                Search_Member('IT_Cinema_Member.txt','')
                print()
            case '4':
                Delete_Member('IT_Cinema_Member.txt')
                print()
            case '5':
                Show_All_Member('IT_Cinema_Member.txt')
                print()
            case '6':
                break

# ========================================= ฟังก์ชันย่อย ========================================  

def New_member(filename): #เพิ่มสามาชิกใหม่
    mem_code = ""
    try:
        with open(filename,'r',encoding='utf-8') as All_member: #ถ้าเจอไฟล์
            lines = All_member.readlines()
            if not lines:
                mem_code = "MEM0001"
            else:
                last_line = lines[-1].strip()
                last_mem_code = last_line.split(',')[0]
                last_num = int(last_mem_code[3:])
                new_num = last_num + 1
                mem_code = f"MEM{new_num:0>4}"
    except FileNotFoundError: #ถ้าไม่เจอไฟล์
        mem_code = "MEM0001"
    finally: 
        with open(filename,'a',encoding='utf-8') as All_member:
            FName_mem = input("Enter Member Frist Name : ").strip().upper()
            LName_mem = input("Enter Member Last Name : ").strip().upper()
            phone_mem = input("Enter Member Telephone Number : ").strip()
            phone_mem = phone_mem.replace('-', '').replace(' ', '').replace('_', '')
            All_new = f'{mem_code},{FName_mem} {LName_mem},{phone_mem},{str(datetime.date.today())},{0}\n'
            All_member.write(All_new)

def Edit_Member(filename): #แก้ไขข้อมูลสมาชิก
    All_Member_information = []
    All_new = ""
    while True: #ป้อนข้อมูลผู้ใช้ตรวจสอบความแน่ใจ
        Member = input("Enter member Code (MEM-0000): MEM-")
        if len(Member) == 4 : break
        else : print("Try again, enter only 4 numbers.\n")
    found = Search_Member(filename,Member)
    if found:
        confirm = input("Want to edit this member (Y-yes / N-no) : ").strip().upper()
        if confirm == 'Y' or 'YES':            
            FName_mem = input("Enter Member Frist Name : ").strip().upper()
            LName_mem = input("Enter Member Last Name : ").strip().upper()
            phone_mem = input("Enter Member Telephone Number : ").strip()
            phone_mem = phone_mem.replace('-', '').replace(' ', '').replace('_', '')
            
            with open(filename,'r',encoding='utf-8') as All_member: #อ่านข้อมูลมาเก็บไว้
                for line in All_member:
                       All_Member_information.append(line.strip('\n').split(','))
            
            with open(filename,'w',encoding='utf-8') as All_member: #เขียนข้อมูลทับ
                for line in All_Member_information:
                    old_name = line[1].split(' ')
                    old_phone = line[2]
                    Full_name_mem = ''
                    if Member in line[0][3:] :
                        if FName_mem and LName_mem != "":Full_name_mem = FName_mem + ' ' + LName_mem
                        elif FName_mem == "" and LName_mem != "" : Full_name_mem = old_name[0] + ' ' + LName_mem    
                        elif FName_mem != "" and LName_mem == "" : Full_name_mem = FName_mem + ' ' + old_name[1]
                        else : Full_name_mem += line[1]
                        if phone_mem != "" : new_phone_mem = phone_mem
                        else : new_phone_mem = old_phone
                    if Member in line[0][3:] :
                        All_new += f"MEM{Member},{Full_name_mem},{new_phone_mem},{line[3]},{line[4]}\n"
                    else :
                        All_new += f"MEM{line[0][3:]},{line[1]},{old_phone},{line[3]},{line[4]}\n"
                All_member.write(All_new)
            print("Member information has been successfully edited...")          
                     
def Search_Member(filename,Edit_who): # ค้นหาสมาชิก
    print()
    found = False
    if len(Edit_who) == 4: 
        Done = False 
        Member = Edit_who
    else : Done = True
    while Done:
        Member = input("Enter member Code (MEM-0000): MEM-")
        if len(Member) == 4 : break
        else : print("Try again, enter only 4 numbers.\n")
    with open(filename,'r',encoding='utf-8') as All_member:
        for i in All_member:
            Member_information = i.strip('\n').split(',')
            if Member in Member_information[0][3:] : 
                found = True
                break
        if found :
            if int(Member_information[4]) >= 3000 : Member_type = 'VVIP'
            elif int(Member_information[4]) >= 1500 : Member_type = 'VIP'
            else : Member_type = 'Member'
            show_Member = f"{' members found ':=^40}\n| Member Code : {Member_information[0]:<23}|\n| Member type : {Member_type:<23}|\n| Name : {Member_information[1]:<30}|\n" 
            show_Member += f"| Telephone Number : {Member_information[2]:<18}|\n| Member registration date : {Member_information[3]:<10}|\n| Points : {Member_information[4]:<28}|\n"+('='*40)
            print(show_Member)
            return True #ส่งไปให้ Edit_Member 
        else :
            print("No members found.")
            return False #ส่งไปให้ Edit_Member 

def Delete_Member(filename): #ลบสมาชิก
    All_Member_information = []
    All_new = ""
    while True: #ป้อนข้อมูลผู้ใช้ตรวจสอบความแน่ใจ
        Member = input("Enter member Code (MEM-0000): MEM-")
        if len(Member) == 4 : break
        else : print("Try again, enter only 4 numbers.\n")
    found = Search_Member(filename,Member)
    if found:
        confirm = input("Want to Delete this member (Y-yes / N-no) : ").strip().upper()
        if confirm == 'Y' or 'YES':
            with open(filename,'r',encoding='utf-8') as All_member: #อ่านข้อมูลมาเก็บไว้
                for line in All_member:
                       All_Member_information.append(line.strip('\n').split(','))
            with open(filename,'w',encoding='utf-8') as All_member: #เขียนข้อมูลทับ
                for line in All_Member_information:
                    if Member in line[0][3:] :
                        pass
                    else :
                        All_new += f"MEM{line[0][3:]},{line[1]},{line[2]},{line[3]},{line[4]}\n"
                All_member.write(All_new) 
            print("Member information has been successfully deleted...")

def Show_All_Member(filename): #โชว์สมาชิกทุกคน
    print()
    All_Member_information = []
    with open(filename,'r',encoding='utf-8') as All_member: #อ่านข้อมูลมาเก็บไว้
        for line in All_member:
            All_Member_information.append(line.strip('\n').split(','))
    
    result = f"+{'='*85}+\n"
    result += f"|  Member  |  Type  |        Name        |   Phone number   |     Date    |   Point   |\n+{'='*85}+\n"
    for line in All_Member_information : #โชว์ข้อมูลสมาชิก
        if int(line[4]) >= 3000 : Type_mem = 'VVIP' # ตรวจระดับสมาชิก
        elif int(line[4]) >= 1500 : Type_mem = 'VIP'
        else : Type_mem = 'Member'
        result += f"| {line[0]:<8} | {Type_mem:<6} | {line[1]:<18} | {line[2]:^16} | {line[3]:<11} | {int(line[4]):>9,.2f} |\n"
    result += f"+{'='*85}+"
    print(result)
    
#==================================================================================Report==================================================================================

def Report_cinema(): # Main Functions
    print()
    menu = "====== Manage member ======\n"
    menu += "1. Add New Member\n2. Edit Member\n3. Search Member\n4. Delete member\n5. Show all Member\n6. main menu\n"
    menu += ("="*30) + "\nEnter your choice : "
    while True:
        choice = input(menu)
        match choice:
            case '1':
                pass
            case '2':
                pass
            case '3':
                pass
            case '4':
                pass
            case '5':
                pass
            case '6':
                break