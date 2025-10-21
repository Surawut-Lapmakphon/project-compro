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
    
    # โหลดข้อมูลหนัง
    movies = load_movies("Movie_Data.txt")
    show_all_movies(movies)
    
    movie_title = "Unknown" # สำหรับใช้ในใบเสร็จ
    while True: #ป้อนข้อมูลผู้ใช้ตรวจสอบความแน่ใจ
        choose_movie = input("Enter the movie you want (MV-0000) : MV-")
        if len(choose_movie) == 4 : 
            # (ปรับปรุง) ตรวจสอบว่ามีหนังนี้จริงหรือไม่
            found_movie = False
            for m in movies:
                if m['id'] == f"MV{choose_movie}":
                    movie_title = m['title']
                    found_movie = True
                    break
            if found_movie:
                break
            else:
                print(f"Movie ID 'MV-{choose_movie}' not found. Try again.\n")
        else : 
            print("Try again, enter only 4 numbers.\n")
    
    Member = '' # รหัสสมาชิก (เฉพาะตัวเลข 4 หลัก)
    R_U_Member = input("Are you a member (Y-yes / N-no) : ").strip().upper()
    
    if R_U_Member == 'Y': # หาข้อมูลสมาชิก (แก้ไขตรรกะ)
                while True: # ป้อนข้อมูลผู้ใช้ตรวจสอบความแน่ใจ
                    while True:
                        Member_code_input = input("Enter member Code (MEM-0000): MEM-")
                        if len(Member_code_input) == 4 : break
                        else : print("Try again, enter only 4 numbers.\n")
                    
                    if Search_Member('IT_Cinema_Member.txt', Member_code_input): # ตรวจสอบว่ามีสมาชิกจริง
                        confirm = input("Is this your member information (Y-yes / N-no) : ").strip().upper()
                        if confirm == 'Y': 
                            Member = Member_code_input # เก็บเฉพาะรหัส 4 หลัก
                            break
                        else:
                            # ถ้าผู้ใช้บอกว่าไม่ใช่ ให้วนกลับไปป้อนรหัสใหม่
                            continue 
                    else:
                        # Search_Member คืนค่า False (ไม่พบ)
                        # (Search_Member มีการ print "No members found." อยู่แล้ว)
                        ask_again = input("Try again? (Y-yes / N-no) : ").strip().upper()
                        if ask_again != 'Y':
                            Member = '' # ยืนยันว่าไม่ได้เป็นสมาชิก
                            break # ออกจากลูปการค้นหาสมาชิก
    
    # else : Member = '' (กำหนดไว้เริ่มต้นแล้ว)

    sit_total_many_price = check_the_showtimes() # [choose_showtime, total, many_sit, choose_sit]
    
    # เรียกใช้ฟังก์ชันส่วนลด (ต้องแก้ Member_privileges ด้วย)
    Discounts_Ntotal_levels = Member_privileges(sit_total_many_price[1], Member)
    # ควรคืนค่า: [Discounts, new_total, Type_mem, add_point]

    # แยกตัวแปรเพื่อง่ายต่อการอ่าน
    showtime_choice = sit_total_many_price[0]
    total_price = sit_total_many_price[1]
    num_seats = sit_total_many_price[2]
    seat_type = sit_total_many_price[3]
    
    discount_percent = Discounts_Ntotal_levels[0]
    final_price = Discounts_Ntotal_levels[1]
    member_type = Discounts_Ntotal_levels[2]
    points_added = Discounts_Ntotal_levels[3] # รับแต้มที่เพิ่มมาใหม่

    # (ปรับปรุง) ดึงข้อมูลรอบฉายเพื่อแสดงในใบเสร็จ
    showtime_details = {
        '1': "09:00 AM. (Thai/None)",
        '2': "01:00 PM. (English/Thai)",
        '3': "05:00 PM. (Thai/English)",
        '4': "09:00 PM. (English/English)"
    }
    showtime_str = showtime_details.get(showtime_choice, "Unknown")

    # ===== ส่วนที่ 1: ทำใบเสร็จให้สมบูรณ์และพิมพ์ =====
    print("\n" + "="*70)
    print(f"{'RECEIPT - IT CINEMA':^70}")
    print("="*70)
    print(f"Sale ID: {sale_code}")
    print(f"Date:    {datetime.date.today()}")
    print("-" * 70)
    print(f"Movie:    {movie_title} (MV-{choose_movie})")
    print(f"Showtime: {showtime_str}")
    print(f"Seats:    {num_seats} x {seat_type}")
    print("-" * 70)
    print(f"{'Subtotal:':<60} {total_price:,.2f} THB")
    
    if Member: # ถ้าเป็นสมาชิก
        print(f"Member: MEM-{Member} ({member_type})")
        print(f"{'Discount:':<60} -{discount_percent}%")
        print(f"{'Points Added:':<60} +{points_added:,.2f} Points")
        print("." * 70)
        print(f"{'Final Price:':<60} {final_price:,.2f} THB")
    else: # ถ้าไม่ใช่สมาชิก
        print(f"{'Discount:':<60} 0%")
        print("." * 70)
        print(f"{'Final Price:':<60} {total_price:,.2f} THB")
        
    print("="*70)
    print(f"{'Thank you!':^70}\n")
    
    # ===== ส่วนที่ 2: บันทึกข้อมูลการขายลงไฟล์ =====
    try:
        with open('IT_Cinema_Sales.txt', 'a', encoding='utf-8') as f:
            # รูปแบบ: SaleID,Date,MovieID,ShowtimeChoice,SeatType,NumSeats,TotalPrice,Discount,FinalPrice,MemberID
            sale_data_line = (
                f"{sale_code},{datetime.date.today()},MV-{choose_movie},"
                f"{showtime_choice},{seat_type},{num_seats},"
                f"{total_price},{discount_percent},{final_price},"
                f"{'MEM-' + Member if Member else 'N/A'}\n"
            )
            f.write(sale_data_line)
            print("Sale recorded successfully.")
    except Exception as e:
        print(f"Error saving sale data: {e}")


def check_the_showtimes(): #เลือกรอบฉาย ประเภทที่นั่ง และ จำนวนที่นั่ง
    # ... (โค้ดเดิม ไม่มีการเปลี่ยนแปลง)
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
    
    # (ปรับปรุง) ตรวจสอบการป้อนจำนวนที่นั่ง
    while True:
        many_sit = input("How many seats do you want to buy : ")
        if many_sit.isdigit() and int(many_sit) > 0:
            many_sit = int(many_sit)
            break
        else:
            print("Please enter a valid number (more than 0).")

    total = many_sit * price
    return [choose_showtime, total, many_sit, choose_sit]    

def Member_privileges(total, Member): # Member คือรหัส 4 หลัก หรือ ''
    All_Member_information = []
    All_new = ''
    
    # --- ค่าเริ่มต้นสำหรับคนที่ไม่ใช่สมาชิก หรือ หาไม่เจอ ---
    Discounts = 0
    Type_mem = 'Non-Member'
    new_total = total
    add_point = 0 # <-- แก้เป็น int
    found_member = False
    
    if not Member: # ถ้า Member == '' (คือไม่ได้เป็นสมาชิก)
        return [Discounts, new_total, Type_mem, add_point] # คืนค่าเริ่มต้น

    # --- ถ้าเป็นสมาชิก (Member มีค่า) ---
    try:
        with open('IT_Cinema_Member.txt','r',encoding='utf-8') as All_member: #อ่านข้อมูลมาเก็บไว้
            for line in All_member:
                All_Member_information.append(line.strip('\n').split(','))
    except FileNotFoundError:
        print("Member file not found. Cannot apply discount.")
        return [Discounts, new_total, Type_mem, add_point] # คืนค่าเริ่มต้น

    # ค้นหาสมาชิก
    for line in All_Member_information:
        if Member in line[0][3:] : # ถ้ารหัสสมาชิกตรงกัน
            found_member = True
            
            # --- แก้ไขการอ่าน (เหมือนขั้นตอนที่ 1) ---
            current_points = int(float(line[4])) # อ่าน '25.0' -> 25
            # -----------------------------------
            
            if current_points >= 3000 : # ตรวจระดับสมาชิก
                Type_mem = 'VVIP'
                Discounts = 20
            elif current_points >= 1500 :
                Type_mem = 'VIP'
                Discounts = 15
            else :
                Type_mem = 'Member'
                Discounts = 5
            break # เจอสมาชิกแล้ว หยุดค้นหา
    
    if not found_member:
        # ป้อนรหัสมา แต่หาไม่เจอ
        print(f"Member MEM-{Member} not found in database. No discount applied.")
        return [0, total, 'Non-Member', 0] # คืนค่าเริ่มต้น

    # --- คำนวณส่วนลดและแต้ม ---
    new_total = total * (1 - (Discounts / 100))
    
    # --- นี่คือจุดที่แก้ไข (การเขียน) ---
    add_point = int(new_total // 20) # แปลง 25.0 -> 25 (int)
    # --------------------------------

    # --- อัปเดตไฟล์สมาชิก (เขียนทับ) ---
    try:
        with open('IT_Cinema_Member.txt','w',encoding='utf-8') as All_member:
            for line_data in All_Member_information:
                
                # แก้ไขการอ่าน/เขียนในลูปด้วย
                current_points_val = int(float(line_data[4])) # อ่าน '25.0' -> 25

                if Member in line_data[0][3:] :
                    new_points = current_points_val + add_point # int + int
                    line_data[4] = str(new_points) # บันทึกเป็น '25'
                else:
                    # บันทึกข้อมูลเก่ากลับเป็น int string ด้วย
                    line_data[4] = str(current_points_val)
                
                All_new += f"{line_data[0]},{line_data[1]},{line_data[2]},{line_data[3]},{line_data[4]}\n"
            
            All_member.write(All_new)
    except Exception as e:
        print(f"Error updating member points: {e}")

    return [Discounts, new_total, Type_mem, add_point] # คืนค่าที่คำนวณได้

            
    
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
    
    try: # เพิ่ม try-except กันไฟล์ไม่เจอ
        with open(filename,'r',encoding='utf-8') as All_member:
            for i in All_member:
                Member_information = i.strip('\n').split(',')
                if Member in Member_information[0][3:] : 
                    found = True
                    break
            if found :
                
                # --- นี่คือจุดที่แก้ไข ---
                try:
                    # แปลง '25.0' (str) -> 25.0 (float) -> 25 (int)
                    points = int(float(Member_information[4])) 
                except (ValueError, IndexError):
                    points = 0 # ถ้าข้อมูลแต้มพัง ให้ถือว่าเป็น 0
                
                if points >= 3000 : Member_type = 'VVIP'
                elif points >= 1500 : Member_type = 'VIP'
                else : Member_type = 'Member'
                # -------------------------

                show_Member = f"{' members found ':=^40}\n| Member Code : {Member_information[0]:<23}|\n| Member type : {Member_type:<23}|\n| Name : {Member_information[1]:<30}|\n" 
                show_Member += f"| Telephone Number : {Member_information[2]:<18}|\n| Member registration date : {Member_information[3]:<10}|\n| Points : {points:<28}|\n"+('='*40) # ใช้ 'points' ที่แปลงแล้ว
                print(show_Member)
                return True #ส่งไปให้ Edit_Member 
            else :
                print("No members found.")
                return False #ส่งไปให้ Edit_Member 
                
    except FileNotFoundError:
        print(f"!!! Error: File '{filename}' not found. !!!")
        return False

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
    try: # เพิ่ม try-except กันไฟล์ไม่เจอ
        with open(filename,'r',encoding='utf-8') as All_member: #อ่านข้อมูลมาเก็บไว้
            for line in All_member:
                All_Member_information.append(line.strip('\n').split(','))
    except FileNotFoundError:
        print(f"!!! Error: File '{filename}' not found. !!!")
        return
    
    result = f"+{'='*85}+\n"
    result += f"|  Member  |  Type  |        Name        |   Phone number   |     Date    |   Point   |\n+{'='*85}+\n"
    for line in All_Member_information : #โชว์ข้อมูลสมาชิก
        try: # เพิ่ม try-except กันข้อมูลในแถวพัง
            
            # --- นี่คือจุดที่แก้ไข ---
            points = int(float(line[4]))
            # ---------------------

            if points >= 3000 : Type_mem = 'VVIP' # ตรวจระดับสมาชิก
            elif points >= 1500 : Type_mem = 'VIP'
            else : Type_mem = 'Member'
            
            # --- แก้ไขการแสดงผลให้ใช้ points ที่แปลงแล้ว ---
            result += f"| {line[0]:<8} | {Type_mem:<6} | {line[1]:<18} | {line[2]:^16} | {line[3]:<11} | {points:>9,} |\n"
        
        except (IndexError, ValueError, TypeError):
             print(f"| !!! Corrupted member data line skipped: {line} !!!")
            
    result += f"+{'='*85}+"
    print(result)
    
#==================================================================================Report==================================================================================

def load_sales_data(filename='IT_Cinema_Sales.txt'):
    """
    (ฟังก์ชันช่วย) โหลดข้อมูลการขายทั้งหมดจากไฟล์
    """
    sales = []
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                data = line.strip().split(',')
                if len(data) == 10: # ตรวจสอบว่าข้อมูลครบ 10 ช่อง
                    sales.append(data)
    except FileNotFoundError:
        print(f"!!! Report error: ไม่พบไฟล์ '{filename}' !!!")
        return None
    except Exception as e:
        print(f"!!! Error reading sales data: {e} !!!")
        return None
    return sales

# --- 1. รายงานสรุปยอดขาย (แยกตามภาพยนตร์) ---
def report_movie_performance():
    """รายงานสรุปยอดขายแยกตามภาพยนตร์"""
    print("\n--- 1. รายงานสรุปยอดขาย (แยกตามภาพยนตร์) ---")
    
    all_sales = load_sales_data()
    # เรียกใช้ฟังก์ชัน load_movies() ที่อยู่ในส่วน Manage_Movie
    movies_db = load_movies("Movie_Data.txt") 

    if all_sales is None or not all_sales:
        print("ยังไม่มีข้อมูลการขาย")
        return
    if not movies_db:
        print("ไม่พบข้อมูลภาพยนตร์ (Movie_Data.txt)")
        return

    # สร้าง dict เพื่อหาชื่อหนังจาก ID (Key คือ 'MV0001', 'MV0002')
    movie_titles = {movie['id']: movie['title'] for movie in movies_db}

    # รวบรวมข้อมูล
    movie_stats = {} # Key: MovieID, Value: [Total Revenue, Total Tickets]
    
    # [0:SaleID, ..., 2:MovieID, ..., 5:NumSeats, ..., 8:FinalPrice]
    for sale in all_sales:
        movie_id_from_sales = sale[2] # นี่คือ 'MV-0001' (มีขีด)
        if movie_id_from_sales not in movie_stats:
            movie_stats[movie_id_from_sales] = [0.0, 0] # [Revenue, Tickets]
        
        movie_stats[movie_id_from_sales][0] += float(sale[8]) # ยอดขายสุทธิ
        movie_stats[movie_id_from_sales][1] += int(sale[5])   # จำนวนที่นั่ง
    
    if not movie_stats:
        print("ยังไม่มีการบันทึกยอดขายของหนังเรื่องใด")
        return
        
    # เรียงลำดับตามยอดขาย (index 0 ของ value) จากมากไปน้อย
    sorted_stats = sorted(movie_stats.items(), key=lambda item: item[1][0], reverse=True)

    print(f"+{'='*75}+")
    print(f"| {'ชื่อภาพยนตร์ (ID)':<40} | {'จำนวนที่นั่ง (ใบ)':>15} | {'ยอดขายสุทธิ (บาท)':>15} |")
    print(f"+{'-'*75}+")
    
    for movie_id_with_dash, (revenue, tickets) in sorted_stats:
        # แปลง 'MV-0001' (มีขีด) ให้เป็น 'MV0001' (ไม่มีขีด)
        movie_id_no_dash = movie_id_with_dash.replace("-", "") 
        # ค้นหาชื่อหนังโดยใช้ ID ที่ไม่มีขีด
        title = movie_titles.get(movie_id_no_dash, f"Unknown") 
        
        title_str = f"{title} ({movie_id_with_dash})"
        print(f"| {title_str:<40} | {tickets:>15} | {revenue:>15,.2f} |")
    
    print(f"+{'='*75}+")

# --- 2. รายงานสรุปยอดขายทั้งหมด ---
def report_grand_total_sales():
    print("\n--- 2. รายงานสรุปยอดขายทั้งหมด (All Time) ---")
    all_sales = load_sales_data()
    if all_sales is None or not all_sales:
        print("ยังไม่มีข้อมูลการขาย")
        return

    total_revenue = 0.0
    total_tickets = 0
    total_discount_amount = 0.0
    
    # [0:SaleID, ..., 5:NumSeats, 6:TotalPrice, 7:Discount%, 8:FinalPrice]
    for sale in all_sales:
        total_tickets += int(sale[5])
        total_revenue += float(sale[8])
        subtotal = float(sale[6])
        final_price = float(sale[8])
        total_discount_amount += (subtotal - final_price)

    print(f"\n===== สรุปยอดขายรวมทั้งหมด =====")
    print(f"จำนวนธุรกรรม (บิล): {len(all_sales)} รายการ")
    print(f"จำนวนตั๋วที่ขายได้: {total_tickets} ที่นั่ง")
    print(f"ส่วนลดสะสมทั้งหมด:  {total_discount_amount:,.2f} บาท")
    print(f"ยอดขายสุทธิทั้งหมด: {total_revenue:,.2f} บาท")
    print("=" * 40)

# --- 3. ประวัติการซื้อของสมาชิก ---
def report_member_history():
    print("\n--- 3. ประวัติการซื้อของสมาชิก ---")
    member_code = input("ป้อนรหัสสมาชิก (MEM-0000): MEM-")
    if len(member_code) != 4:
        print("Try again, enter only 4 numbers.\n")
        return

    # ตรวจสอบว่ามีสมาชิกจริง (เรียกใช้ฟังก์ชันจากส่วน Manage_Member)
    if not Search_Member('IT_Cinema_Member.txt', member_code):
        # Search_Member() จะพิมพ์ "No members found." เอง
        return
    
    all_sales = load_sales_data()
    if all_sales is None:
        return

    member_sales = []
    member_id_full = f"MEM-{member_code}"
    
    for sale in all_sales:
        if sale[9] == member_id_full: # sale[9] is MemberID
            member_sales.append(sale)

    if not member_sales:
        print(f"ไม่พบประวัติการซื้อสำหรับสมาชิก {member_id_full}")
        return

    print(f"\n--- ประวัติการซื้อของ {member_id_full} ---")
    header = f"| {'SaleID':<6} | {'Date':<10} | {'MovieID':<7} | {'Seats':>5} | {'Final Price':>12} |"
    print("+" + "=" * (len(header)-2) + "+")
    print(header)
    print("+" + "-" * (len(header)-2) + "+")
    
    total_spent = 0.0
    # [0:SaleID, 1:Date, 2:MovieID, ..., 5:NumSeats, ..., 8:FinalPrice]
    for sale in member_sales:
        print(f"| {sale[0]:<6} | {sale[1]:<10} | {sale[2]:<7} | {int(sale[5]):>5} | {float(sale[8]):>12,.2f} |")
        total_spent += float(sale[8])
    
    print("+" + "=" * (len(header)-2) + "+")
    print(f"ยอดใช้จ่ายรวม: {total_spent:,.2f} บาท")

# --- 4. รายงานตรวจสอบสิทธิ์รับคูปอง (Placeholder) ---
def report_coupon_check():
    print("\n--- 4. รายงานตรวจสอบสิทธิ์รับคูปองของสมาชิก ---")
    print("(*** นโยบายคูปองสมมติ: สะสมครบ 2,000 แต้ม แลกรับคูปอง 1 ใบ ***)")
    
    COUPON_THRESHOLD = 2000 # แต้มที่กำหนด (ตัวเลขสมมติ)
    
    All_Member_information = []
    try:
        with open('IT_Cinema_Member.txt','r',encoding='utf-8') as All_member:
            for line in All_member:
                All_Member_information.append(line.strip('\n').split(','))
    except FileNotFoundError:
        print("!!! ไม่พบไฟล์ IT_Cinema_Member.txt !!!")
        return

    if not All_Member_information:
        print("ยังไม่มีข้อมูลสมาชิก")
        return

    print(f"\n--- สมาชิกที่มีสิทธิ์ได้รับคูปอง (มี {COUPON_THRESHOLD:,} แต้มขึ้นไป) ---")
    header = f"| {'MemberID':<10} | {'Name':<25} | {'Points':>10} |"
    print("+" + "=" * (len(header)-2) + "+")
    print(header)
    print("+" + "-" * (len(header)-2) + "+")
    
    count = 0
    for line in All_Member_information:
        try:
            # --- นี่คือจุดที่แก้ไข ---
            points = int(float(line[4])) # แปลง '25.0' (str) -> 25 (int)
            # ---------------------
            
            if points >= COUPON_THRESHOLD:
                count += 1
                print(f"| {line[0]:<10} | {line[1]:<25} | {points:>10,} |")
        except (IndexError, ValueError):
            print(f"| !!! ข้อมูลผิดพลาดในแถว: {','.join(line)} !!!")

    print("+" + "=" * (len(header)-2) + "+")
    if count == 0:
        print("ไม่พบสมาชิกที่มีแต้มถึงเกณฑ์")
    else:
        print(f"พบสมาชิกที่มีสิทธิ์ {count} คน")

# --- เมนูหลักของรายงาน (อัปเดตใหม่) ---
def Report_cinema(): # Main Functions
    print()
    menu = "====== เมนูออกรายงาน (Reports) ======\n"
    menu += "1. รายงานสรุปยอดขาย (แยกตามภาพยนตร์)\n"
    menu += "2. รายงานสรุปยอดขายทั้งหมด\n"
    menu += "3. พิมพ์ใบเสร็จ/ประวัติการซื้อของสมาชิก\n"
    menu += "4. รายงานตรวจสอบสิทธิ์รับคูปองของสมาชิก\n"
    menu += "5. รายงานข้อมูลภาพยนตร์ทั้งหมด\n"
    menu += "6. รายงานข้อมูลสมาชิกทั้งหมด\n"
    menu += "7. กลับเมนูหลัก\n"
    menu += ("="*30) + "\nEnter your choice : "
    
    while True:
        choice = input(menu)
        match choice:
            case '1':
                report_movie_performance() # (ฟังก์ชันเดิมที่แก้ไขแล้ว)
                print()
            case '2':
                report_grand_total_sales() # (ฟังก์ชันใหม่)
                print()
            case '3':
                report_member_history() # (ฟังก์ชันใหม่)
                print()
            case '4':
                report_coupon_check() # (ฟังก์ชันใหม่ - สมมติฐาน)
                print()
            case '5':
                # เรียกใช้ฟังก์ชันจากส่วน Manage_Movie
                print("\n--- 5. รายงานข้อมูลภาพยนตร์ทั้งหมด ---")
                movies = load_movies("Movie_Data.txt")
                show_all_movies(movies)
                print()
            case '6':
                # เรียกใช้ฟังก์ชันจากส่วน Manage_Member
                print("\n--- 6. รายงานข้อมูลสมาชิกทั้งหมด ---")
                Show_All_Member('IT_Cinema_Member.txt')
                print()
            case '7':
                print("⬅ Back to Main...")
                break
            case _:
                print("Please type again. (1-6 or 7) ")