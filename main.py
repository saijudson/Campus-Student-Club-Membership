"""GROUP 4: STUDENT CLUB - Two basic classes, members.txt for persistence."""


class ClubMember:
    """Stores the details of ONE registered club member."""

    def __init__(self, student_id, name, department, contact):
        self.student_id = student_id
        self.name = name
        self.department = department
        self.contact = contact  # Keep a phone as TEXT to preserve leading zeros.

    def display(self):
        print(f"{self.student_id} | {self.name} | {self.department} | {self.contact}")

    def update_contact(self, new_contact):
        self.contact = new_contact


class StudentClub:
    """Holds a list of ClubMember objects."""

    def __init__(self):
        self.members = []
        self.load_members()

    def load_members(self):
        try:
            with open("members.txt", "r", encoding="utf-8") as file:
                for line in file:
                    parts = line.strip().split("|")
                    if len(parts) == 4:
                        member = ClubMember(parts[0], parts[1], parts[2], parts[3])
                        self.members.append(member)
        except FileNotFoundError:
            pass

    def save_members(self):
        # Rewriting ALL members also removes deleted members from the text file.
        with open("members.txt", "w", encoding="utf-8") as file:
            for member in self.members:
                file.write(f"{member.student_id}|{member.name}|"
                           f"{member.department}|{member.contact}\n")

    def ask_text(self, prompt):
        while True:
            value = input(prompt).strip()
            if value and "|" not in value:
                return value
            print("Enter non-empty text without |.")

    def find_member(self, student_id):
        for member in self.members:
            if member.student_id.upper() == student_id.upper():
                return member
        return None

    def register_member(self):
        student_id = self.ask_text("Student ID (e.g. S101): ").upper()
        if self.find_member(student_id):
            print("Student ID already registered.")
            return
        name = self.ask_text("Student name: ")
        department = self.ask_text("Department: ")
        contact = self.ask_text("Contact number: ")
        self.members.append(ClubMember(student_id, name, department, contact))
        self.save_members()
        print("Member registered.")

    def view_members(self):
        if not self.members:
            print("No registered members.")
        for member in self.members:
            member.display()
        print(f"Total members: {len(self.members)}")

    def search_members(self):
        query = self.ask_text("Search by student ID or part of name: ").lower()
        found = False
        for member in self.members:
            if query == member.student_id.lower() or query in member.name.lower():
                member.display()
                found = True
        if not found:
            print("No matching members.")

    def change_contact(self):
        member = self.find_member(self.ask_text("Student ID to update: "))
        if member is None:
            print("Member not found.")
            return
        new_contact = self.ask_text("New contact: ")
        member.update_contact(new_contact)
        self.save_members()
        print("Contact updated and saved.")
        print(f"New contact number: {member.contact}")

    def remove_member(self):
        member = self.find_member(self.ask_text("Student ID to remove: "))
        if member is None:
            print("Member not found.")
            return
        if input("Remove this member? (Y/N): ").strip().upper() == "Y":
            self.members.remove(member)  # Remove this OBJECT from the list.
            self.save_members()  # Rewrite text file WITHOUT the removed member.
            print("Member removed.")
        else:
            print("Removal cancelled.")

    def filter_department(self):
        department = self.ask_text("Exact department name: ").lower()
        found = False
        count = 0
        for member in self.members:
            if member.department.lower() == department:
                member.display()
                found = True
                count += 1
        if not found:
            print("No members in this department.")
        print(f"Total Department members: {count}")

    def start(self):
        while True:
            print("\n=== CAMPUS STUDENT CLUB ===")
            print("1. Register member\n2. View all\n3. Search member")
            print("4. Update contact\n5. Remove member\n6. Filter department\n7. Exit")
            choice = input("Choose 1-7: ").strip()
            if choice == "1":
                self.register_member()
            elif choice == "2":
                self.view_members()
            elif choice == "3":
                self.search_members()
            elif choice == "4":
                self.change_contact()
            elif choice == "5":
                self.remove_member()
            elif choice == "6":
                self.filter_department()
            elif choice == "7":
                print("Goodbye!")
                break
            else:
                print("Invalid menu choice.")


club = StudentClub()
club.start()
