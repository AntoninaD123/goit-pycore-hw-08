import pickle

class Record:
    """Class for storing contact information about one person."""
    def __init__(self, name, phone=None, email=None, birthday=None):
        self.name = name
        self.phone = phone
        self.email = email
        self.birthday = birthday

    def __str__(self):
        return f"{self.name}: {self.phone or '-'}, {self.email or '-'}, {self.birthday or '-'}"


class AddressBook:
    """Class for storing all records (contacts)."""
    def __init__(self):
        self.contacts = {}

    def add_record(self, record: Record):
        self.contacts[record.name] = record

    def find(self, name):
        return self.contacts.get(name)

    def delete(self, name):
        if name in self.contacts:
            del self.contacts[name]

    def __str__(self):
        if not self.contacts:
            return "Address book is empty."
        return "\n".join(str(record) for record in self.contacts.values())


def save_data(book, filename="addressbook.pkl"):
    """Save address book to a file."""
    with open(filename, "wb") as f:
        pickle.dump(book, f)


def load_data(filename="addressbook.pkl"):
    """Load address book from a file, or create a new one if file does not exist."""
    try:
        with open(filename, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return AddressBook()



def main():
    book = load_data()  
    print("Address book successfully loaded!")

    while True:
        command = input("\nEnter a command (add, show, find, delete, exit): ").strip().lower()

        if command == "add":
            name = input("Name: ")
            phone = input("Phone: ")
            email = input("Email: ")
            birthday = input("Birthday: ")
            record = Record(name, phone, email, birthday)
            book.add_record(record)
            print(f"✅ Contact {name} added.")

        elif command == "show":
            print("\n--- Address Book ---")
            print(book)

        elif command == "find":
            name = input("Enter name to search: ")
            record = book.find(name)
            print(record if record else "Contact not found.")

        elif command == "delete":
            name = input("Enter name to delete: ")
            book.delete(name)
            print(f"🗑 Contact {name} deleted (if it existed).")

        elif command == "exit":
            save_data(book)  
            print("💾 Data saved. Goodbye!")
            break

        else:
            print("❗ Unknown command. Please try again.")


if __name__ == "__main__":
    main()
