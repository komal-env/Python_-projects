
class Item:
    campus_name = "CV Raman Global University"
    total_reports = 0

    def __init__(self, item_id, name, category, description, location, date, status):
        self.item_id = item_id
        self.name = name
        self.category = category
        self.description = description
        self.location = location
        self.date = date
        self.status = status

        Item.total_reports += 1

    def display(self):
        print("\n-----------------------------------")
        print("           ITEM DETAILS")
        print("-----------------------------------")
        print(f"Item ID     : {self.item_id}")
        print(f"Item Name   : {self.name}")
        print(f"Category    : {self.category}")
        print(f"Description : {self.description}")
        print(f"Location    : {self.location}")
        print(f"Date        : {self.date}")
        print(f"Status      : {self.status}")
        print("-----------------------------------")

    def update_status(self, new_status):
        self.status = new_status

    @classmethod
    def change_campus(cls, new_name):
        cls.campus_name = new_name

    @staticmethod
    def validate_item(name, category, location):
        return bool(name.strip() and category.strip() and location.strip())


class LostFoundManager:

    def __init__(self):
        self.items = []
        self.load_data()

    def save_data(self):
        with open("lost_found.txt", "w") as file:
            for item in self.items:
                record = [
                    item.item_id,
                    item.name,
                    item.category,
                    item.description,
                    item.location,
                    item.date,
                    item.status
                ]
                file.write("|".join(record) + "\n")

    def load_data(self):
        try:
            with open("lost_found.txt", "r") as file:
                for line in file:
                    data = line.strip().split("|")

                    if len(data) == 7:
                        item = Item(
                            data[0], data[1], data[2],
                            data[3], data[4], data[5], data[6]
                        )
                        self.items.append(item)

        except FileNotFoundError:
            pass

    def add_item(self, status):
        print(f"\n--- REPORT {status.upper()} ITEM ---")

        item_id = input("Enter Item ID: ").strip()

        if not item_id:
            print("Item ID cannot be empty!")
            return

        for item in self.items:
            if item.item_id == item_id:
                print("This Item ID already exists!")
                return

        name = input("Enter Item Name: ").strip()
        category = input("Enter Category: ").strip()
        description = input("Enter Description: ").strip()
        location = input("Enter Location: ").strip()
        date = input("Enter Date (DD-MM-YYYY): ").strip()

        if not Item.validate_item(name, category, location):
            print("Name, category and location cannot be empty!")
            return

        item = Item(
            item_id, name, category,
            description, location, date, status
        )

        self.items.append(item)
        self.save_data()

        print("\nItem reported successfully!")

    def view_items(self, status=None):
        found = False

        for item in self.items:
            if status is None or item.status == status:
                item.display()
                found = True

        if not found:
            print("\nNo records found!")

    def search_item(self):
        keyword = input("\nEnter Item ID or Name to search: ").strip().lower()

        found = False

        for item in self.items:
            if (keyword == item.item_id.lower()
                    or keyword in item.name.lower()):
                item.display()
                found = True

        if not found:
            print("\nItem not found!")

    def claim_item(self):
        item_id = input("\nEnter Item ID to claim: ").strip()

        for item in self.items:
            if item.item_id == item_id:

                if item.status == "Found":
                    print("\nPlease verify ownership with the campus administrator.")
                    confirm = input("Has ownership been verified? (yes/no): ").strip().lower()

                    if confirm == "yes":
                        item.update_status("Returned")
                        self.save_data()
                        print("Item marked as returned successfully!")
                    else:
                        print("Claim not completed.")

                    return

                elif item.status == "Returned":
                    print("This item has already been returned!")
                    return

                else:
                    print("This item is reported lost, not found.")
                    return

        print("Item ID not found!")

    def delete_item(self):
        item_id = input("\nEnter Item ID to delete: ").strip()

        for item in self.items:
            if item.item_id == item_id:
                self.items.remove(item)
                self.save_data()
                print("Item deleted successfully!")
                return

        print("Item not found!")

    def statistics(self):
        lost = 0
        found = 0
        returned = 0

        for item in self.items:
            if item.status == "Lost":
                lost += 1
            elif item.status == "Found":
                found += 1
            elif item.status == "Returned":
                returned += 1

        print("\n========== CAMPUS STATISTICS ==========")
        print("Campus Name    :", Item.campus_name)
        print("Total Reports  :", len(self.items))
        print("Lost Items     :", lost)
        print("Found Items    :", found)
        print("Returned Items :", returned)
        print("=======================================")


def main():
    manager = LostFoundManager()

    while True:
        print("\n========================================")
        print("     SMART CAMPUS LOST & FOUND")
        print("========================================")
        print("1. Report Lost Item")
        print("2. Report Found Item")
        print("3. View All Lost Items")
        print("4. View All Found Items")
        print("5. Search Item")
        print("6. Claim an Item")
        print("7. View Returned Items")
        print("8. Delete Item")
        print("9. Campus Statistics")
        print("10. Change Campus Name")
        print("11. Exit")
        print("========================================")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                manager.add_item("Lost")

            elif choice == 2:
                manager.add_item("Found")

            elif choice == 3:
                manager.view_items("Lost")

            elif choice == 4:
                manager.view_items("Found")

            elif choice == 5:
                manager.search_item()

            elif choice == 6:
                manager.claim_item()

            elif choice == 7:
                manager.view_items("Returned")

            elif choice == 8:
                manager.delete_item()

            elif choice == 9:
                manager.statistics()

            elif choice == 10:
                new_name = input("Enter new campus name: ").strip()

                if new_name:
                    Item.change_campus(new_name)
                    print("Campus name updated!")
                else:
                    print("Campus name cannot be empty!")

            elif choice == 11:
                print("\nThank you for using Smart Campus Lost & Found!")
                break

            else:
                print("Invalid choice! Please select 1-11.")

        except ValueError:
            print("Please enter a valid number!")

        except Exception as e:
            print("Something went wrong:", e)


if __name__ == "__main__":
    main()
