# Mohit Dhillon
# 2501350039

import json
import logging
from pathlib import Path

# Log configuration
logging.basicConfig(
    filename="inventory_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class BookRecord:
    def __init__(self, title, author, isbn, state="available"):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.state = state

    def __str__(self):
        return f"{self.title} ({self.author}) | ISBN: {self.isbn} | Status: {self.state}"

    def to_json(self):
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "state": self.state
        }

    def mark_issued(self):
        if self.state == "available":
            self.state = "issued"
            return True
        return False

    def mark_returned(self):
        if self.state == "issued":
            self.state = "available"
            return True
        return False

    def is_free(self):
        return self.state == "available"


class InventoryManager:
    def __init__(self, db_file="books_data.json"):
        self.db_file = Path(db_file)
        self.records = []
        self.load_data()

    def load_data(self):
        try:
            if self.db_file.exists():
                with open(self.db_file, "r") as f:
                    for item in json.load(f):
                        self.records.append(BookRecord(**item))
            else:
                logging.info("No database found, starting fresh.")
        except Exception as e:
            logging.error(f"Failed to load data: {e}")

    def save_data(self):
        try:
            with open(self.db_file, "w") as f:
                json.dump([r.to_json() for r in self.records], f, indent=4)
        except Exception as e:
            logging.error(f"Failed to save data: {e}")

    def add_new_book(self, record):
        self.records.append(record)
        self.save_data()

    def find_by_title(self, name):
        return [r for r in self.records if name.lower() in r.title.lower()]

    def find_by_isbn(self, isbn):
        for r in self.records:
            if r.isbn == isbn:
                return r
        return None

    def show_all(self):
        if not self.records:
            print("Library is empty.")
        else:
            for r in self.records:
                print(r)


def run_app():
    system = InventoryManager()

    while True:
        print("\n===== Library System =====")
        print("1. Add New Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. View All Books")
        print("5. Search Book by Title")
        print("6. Quit")

        option = input("Choose option: ")

        try:
            if option == "1":
                t = input("Book Title: ")
                a = input("Author Name: ")
                i = input("ISBN: ")
                system.add_new_book(BookRecord(t, a, i))
                print("Book successfully added.")

            elif option == "2":
                i = input("Enter ISBN to issue: ")
                b = system.find_by_isbn(i)
                if b and b.mark_issued():
                    system.save_data()
                    print("Issued successfully.")
                else:
                    print("Not available or ISBN incorrect.")

            elif option == "3":
                i = input("Enter ISBN to return: ")
                b = system.find_by_isbn(i)
                if b and b.mark_returned():
                    system.save_data()
                    print("Returned successfully.")
                else:
                    print("Not issued or incorrect ISBN.")

            elif option == "4":
                system.show_all()

            elif option == "5":
                name = input("Enter title to search: ")
                results = system.find_by_title(name)
                if results:
                    for r in results:
                        print(r)
                else:
                    print("No matching book found.")

            elif option == "6":
                print("Goodbye!")
                break

            else:
                print("Invalid choice.")

        except Exception as e:
            logging.error(f"Operation error: {e}")
            print("An unexpected error occurred.")


if __name__ == "__main__":
    run_app()
