
from datetime import date, timedelta, datetime
from collections import deque
import re

class Book:

    def __init__(self,book_id,title,author,category,publication_year,total_copies,available_copies):
        self.id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.publication_year = publication_year
        self.total_copies = total_copies
        self.available_copies = available_copies
        self.status = "Available"


class Member:

    def __init__(self,member_id,name,email,phone_number,registration_date):
        self.id = member_id
        self.name = name
        self.email = email
        self.phone_number = phone_number
        self.registration_date = registration_date
        self.borrowed_book = []
    def borrow_limits(self):
        pass
    def fine_rates(self):
        pass

class Student(Member):

    def __init__(self,member_id,name,email,phone_number,registration_date,student_id):
        super().__init__(member_id,name,email,phone_number,registration_date)
        self.student_id = student_id
    def borrow_limits(self):
        return 5
    def fine_rates(self):
        return 10

class Staff(Member):

    def __init__(self, member_id, name, email, phone_number, registration_date,staff_id):
        super().__init__(member_id, name, email, phone_number, registration_date)
        self.staff_id = staff_id
    def borrow_limits(self):
        return 7
    def fine_rates(self):
        return 15

class Guest(Member):

    def __init__(self, member_id, name, email, phone_number, registration_date,guest_id):
        super().__init__(member_id, name, email, phone_number, registration_date)
        self.guest_id = guest_id
    def borrow_limits(self):
        return 9
    def fine_rates(self):
        return 20

class BorrowRecord:
    def __init__(self,borrow_id,member_id,book_title):
        self.borrow_id = borrow_id
        self.member_id = member_id
        self.book_title = book_title
        self.borrow_date = date.today()
        self.due_date = date.today() + timedelta(days=14) #2 weeks to return

class ReturnRecord:
    def __init__(self,member_id,book_title):
        self.member_id = member_id
        self.book_title = book_title
        self.return_date = date.today()

class FineRecord:
    def __init__(self,member_id,book_id,amount,fine_status):
        self.member_id = member_id
        self.book_title = book_id
        self.amount = amount
        self.fine_status = fine_status
        self.fine_date = date.today()

class ReserveRecord:
    def __init__(self,member_id,reservation_id,book_id):
        self.member_id = member_id
        self.book_title = book_id
        self.reservation_id = reservation_id
        self.reserve_date = date.today()

class Library:
    def __init__(self):
        self.book_list = []
        self.total_copies = 0
        self.available_copies = 0
        self.member_list = []
        self.borrow_records = []
        self.return_list = []
        self.fine_list = []
        self.reserve_list = []
        self.reservation_queue = deque()

    def all_books(self):
        for book in self.book_list:
            print(book.title, "by", book.author)
        return

    def available_books(self):
        for book in self.book_list:
            if book.available_copies > 0:
                print(f"{book.title} - {book.available_copies}")
        return

    def borrowed_books(self):
        for book in self.borrow_records:
            print(f"{book.book_title} borrowed by {book.member_id}")
        return

    def overdue_books(self):
        for record in self.borrow_records:
            if date.today() > record.due_date:
                days = (date.today() - record.due_date).days
                print(f"{record.book_title} - {days} days overdue - member {record.member_id}")
        return

    def lost_books(self):
        for book in self.book_list:
            if book.status == "Lost":
                print(f"{book.title} is marked as lost")
        return

    def damaged_books(self):
        for book in self.book_list:
            if book.status == "Damaged":
                print(f"{book.title} is marked as damaged")
        return

    def all_members(self):
        for member in self.member_list:
            print(f"{member.name} - ID: {member.member_id}")
        return

    def member_overdue_books(self):
        for record in self.borrow_records:
            if date.today() > record.due_date:
                print(f"{record.member_id} has overdue cook {record.book.title}")
        return

    def member_fine_unpaid(self):
        for record in self.fine_list:
            if record.fine_status == "Unpaid":
                print(f"{record.member_id} has yet to pay his {record.amount} fine")
        return

    def most_borrowed_books(self):
        borrow_count = {}
        for record in self.return_list:
            if record.book.title in borrow_count:
                borrow_count[record.book_title] += 1
            else:
                borrow_count[record.book_title] = 1
        sorted_books = sorted(borrow_count.items(),key = lambda x: x[1], reverse = True)
        for title,count in sorted_books:
            print(f"{title}-borrowed {count} times")

    def get_most_active(self):
        activity_count = {}
        for record in self.return_list:
            if record.member_id in activity_count:
                activity_count[record.member_id] += 1
            else:
                activity_count = 1
        sorted_members = sorted(activity_count.items(), key=lambda x: x[1], reverse = True)
        for member_id,count in sorted_members:
            print(f"Member {member_id}-borrowed {count} times")
        return

    def total_books(self):
        print(f"Total number of books is {self.total_copies}")
        return

    def total_active_borrowing(self):
        print(f"Total number of active borrowings is {len(self.borrow_records)}")
        return

    def borrow_history(self):
        for record in self.borrow_records:
            print(f"{record.book_title}-member->{record.member_id}-return date->{record.return_date}")
        return

class Librarian:

    def __init__(self,librarian_id,library):

        self.librarian_id = librarian_id
        self.library = library

    def add_books(self,book):

        self.library.book_list.append(book)
        print(f"{self.librarian_id} added {book.title} to the Library")
        self.library.total_copies += book.total_copies
        self.library.available_copies += book.available_copies


    def remove_book(self,book):

        if book in self.library.book_list:
            self.library.book_list.remove(book)
            print(f"{self.librarian_id} removed {book.title} from the Library")
            self.library.total_copies -= book.total_copies
            self.library.available_copies -= book.available_copies
        else:
            print(f"{book.title} not found in the library")

    def update_book(self,book,total_copies = None, available_copies = None, category = None):

        if book in self.library.book_list:
            if total_copies is not None:
                self.library.available_copies -= book.total_copies
                book.total_copies = total_copies
                self.library.total_copies += book.total_copies

            if available_copies is not None:
                self.library.available_copies -= book.available_copies
                book.available_copies = available_copies
                self.library.available_copies += book.available_copies

            if category is not None:
                book.category = category

            print(f"{book.title} has been updated")

        else:
            print(f"{book.title} not found in the library")

    def register_members(self,member):

        self.library.member_list.append(member)
        print(f"{member.name} added to Library Membership")

    def manage_borrowing(self,book,member,borrow_id):

        if member not in self.library.member_list:
            print(f"Member Doesnt Exist")
            return
        if book not in self.library.book_list:
            print("Book doesn't exist")
            return
        if book.available_copies == 0:
            print("There are no available copies for this book")
            return
        if book in member.borrowed_book:
            print("You cannot borrow same book twice")
            return
        if len(member.borrowed_book) >= member.borrow_limit():
            print("Borrowing Limit reached")
            return

        book.available_copies -= 1
        self.library.book.available_copies -= 1
        member.borrowed_book.append(book)

        record = BorrowRecord(borrow_id,member.member_id,book.title)
        self.library.borrrowed_records.append(record)
        print(f"{member.name} has borrowed {book.title}")

    def manage_returns(self,book,member,return_id):

        if member not in self.library.member_list:
            print("You're not a member of this library")
            return
        if book not in member.borrow_book:
            print("This book was never borrowed")
            return
        borrow_record = None
        for record in self.library.borrow_records:
            if record.member_id == member.member_id:
                if date.today() < record.borrow_date:
                    print("Return date cannot be earlier than borrow date")
                    return
                borrow_record = record
        member.borrowed_book.remove(book)
        book.available_copies += 1
        self.library.available_copies += 1
        if self.library.reservation_queue:
            next_member, reserved_book =self.library.reservation_queue.popleft()
            if reserved_book == book:
                print(f"{book.title} is now available for {next_member.name}")
        if borrow_record:
            self.library.borrow_records.remove(borrow_record)
        fine = 0
        if date.today() > borrow_record.due_date:
            days_overdue = (date.today() - borrow_record.due_date)
            fine = member.fine_rates() * days_overdue
            print(f"{days_overdue} days overdue, Fine: {fine}")
        else:
            print(f"Returned on time")
        if fine > 0:
            fine_record = FineRecord(member.member_id,book.id,fine,"Unpaid")
            self.library.fine_list.append(fine_record)
        record = ReturnRecord(return_id,member.member_id,book.title)
        self.library.return_records.append(record)
        print(f"{book.title} returned successfully by {member.name}.")

    def reservation(self,member,book,reserve_id):

        if member not in self.library.member_list:
            print("You're not a member of this library")
            return
        if book not in self.library.book_list:
            print("The book doesnt exist")
            return
        if book.available_copies > 0:
            print(f"{book.title} is available, just borrow it directly")
            return
        for record in self.library.reserve_list:
            if record.member_id == member.member_id and record.book_title == book.title:
                print(f"{member.name} already reserved {book.title}")

        self.library.reservation_queue(member, book)
        record = ReserveRecord(reserve_id, member.member_id,book.title)
        self.library.reserve_list.append(record)
        return


if __name__ == "__main__":
    my_library = Library()
    librarian = Librarian("LIBRA001",my_library)

    while True:
        options = [
             "Add Book", "Register Member",
             "Borrow Book",
            "Return Book",
             "View All Books",
             "Exit"
        ]
        for number,value in enumerate(options,start=1):
            print(f"{number}-{value}")

        while True:
            try:
                choice = int(input("Enter option number: "))
                if choice not in [1,2,3,4,5,6]:
                    print("Enter a valid option")
                    continue
                break
            except ValueError:
                print("Enter a valid Input")

        if choice == 1:
            title = input("Enter book title: ").strip().title()
            while title == "" or not title.replace(" ","").isalnum():
                print("Enter a valid title")
                title = input("Enter book title: ").strip().title()
            author = input("Enter Author Name: ").strip().title()
            while author == "" or not author.replace(" ","").isalpha():
                print("Enter a valid input")
                author = input("Enter Author Name: ").strip().title()
            book_id = input("Enter book id: ").strip().upper()
            while book_id == "" or not book_id.isalnum or len(book_id) != 4:
                print("Incorrect book ID")
                book_id = input("Enter book id: ").strip().upper()
            while True:
                try:
                    total_copies = int(input("Enter the total Number of book copies: "))
                    if total_copies == "" or total_copies <= 0:
                        print("Cannot be a negative number or zero")
                        continue
                    year = int(input("Enter Publication Year: "))
                    if year < 1000 or year > 2026:
                        print("Enter a valid year")
                        continue
                    break
                except ValueError:
                    print("Enter a valid command")
            category = input("Category: ").strip().title()
            while category == "" or not category.isalpha():
                print("Enter a valid category")
                category = input("Category: ").strip().title()
            book = Book(book_id,title,author,category,year,total_copies,total_copies)
            librarian.add_books(book)

        elif choice == 2:
            name = input("Enter name: ").strip().title()
            while name == "" or not name.replace(" ","").isalpha():
                print("Enter a valid name")
                name = input("Enter name: ").strip().title()
            email = input("Enter email address").strip()
            pattern = r"^[\w\.-]+@[\w\.-]+\.\w{2,}$"
            while email == "" or not re.match(pattern,email):
                print(f"Enter a valid email {email}")
                email = input("Enter email address").strip()

            while True:
                try:
                    member_id = int(input("Enter ID: "))
                    if member_id == "" or member_id > 1000:
                        print("Enter a valid ID")
                        continue
                    phone_number = int(input("Enter Phone Number: "))
                    if phone_number == "" or phone_number > 9999999999:
                        print("Enter a valid phone number")
                        continue
                    year = input("Enter year: ").strip()
                    datetime.strptime(year, "%Y-%m-%d")
                    break
                except ValueError:
                    print("Enter a valid input")
            member_type = input("(Student,Guest or Staff").strip().title()
            while member_type == "" or member_type not in ["Student","Staff","Guest"]:
                print("Enter a valid student type")
                member_type = input("(Student,Guest or Staff").strip().title()
            if member_type == "Student":
                student_id = input("Student_id: ").strip().title()
                while student_id == "" or not student_id.isalnum() or len(student_id) != 4:
                    print("Enter a valid student if")
                    student_id = input("Student_id: ").strip().upper()
                member = Student(member_id, name, email, phone_number, year,student_id)
            elif member_type == "Guest":
                guest_id = input("Student_id: ").strip().title()
                while guest_id == "" or not guest_id.isalnum() or len(guest_id) != 4:
                    print("Enter a valid guest id: ")
                    guest_id = input("Student_id: ").strip().upper()
                member = Guest(member_id, name, email, phone_number, year,guest_id)
            elif member_type == "Staff":
                staff_id = input("Student_id: ").strip().title()
                while staff_id == "" or not staff_id.isalnum() or len(staff_id) != 4:
                    print("Enter a valid staff id: ")
                    staff_id = input("Student_id: ").strip().upper()
                member = Staff(member_id, name, email, phone_number, year,staff_id)
            librarian.register_members(member)

        elif choice == 3:
           my_library.available_books()

           while True:
               try:
                   member_id = int(input("Enter ID: "))
                   if member_id == "" or member_id > 1000:
                       print("Enter a valid ID")
                       continue
                   break
               except ValueError:
                   print("Enter a valid Id")
           title = input("Enter book title: ").strip().title()
           while title == "" or not title.replace(" ", "").isalnum():
               print("Enter a valid title")
               title = input("Enter book title: ").strip().title()
           book = None
           member = None
           for b in my_library.book_list:
               if b.title == title:
                   book = b
           for m in my_library.member_list:
               if m.member_id == member_id:
                   member = m
           if book and member:
               librarian.manage_borrowing(member,book,"BOK001")
           else:
               print("Book or member not found")

        elif choice == 4:
            while True:
                try:
                    member_id = int(input("Enter ID: "))
                    if member_id == "" or member_id > 1000:
                        print("Enter a valid ID")
                        continue
                    break
                except ValueError:
                    print("Enter a valid Id")
            title = input("Enter book title: ").strip().title()
            while title == "" or not title.replace(" ", "").isalnum():
                print("Enter a valid title")
                title = input("Enter book title: ").strip().title()
            book = None
            member = None
            for b in my_library.book_list:
                if b.title == title:
                    book = b
            for m in my_library.member_list:
                if m.member_id == member_id:
                    member = m
            if book and member:
                librarian.manage_returns(book,member_id,"RET001")
            else:
                print("Book or member not found")

        elif choice == 5:
            my_library.all_books()

        elif choice == 6:
            print("GoodBye...")
            break