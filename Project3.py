contacts = []

def add_contact():
    print("\n===== ADD CONTACT =====")

    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    address = input("Enter Address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    }

    contacts.append(contact)
    print("\n Contact Added Successfully!")

def view_contacts():
    print("\n===== CONTACT LIST =====")

    if not contacts:
        print("No Contacts Found!")
        return

    for i, contact in enumerate(contacts, start=1):
        print(f"\nContact {i}")
        print("Name    :", contact["name"])
        print("Phone   :", contact["phone"])
        print("Email   :", contact["email"])
        print("Address :", contact["address"])
def search_contact():
    print("\n===== SEARCH CONTACT =====")

    keyword = input("Enter Name or Phone Number: ").lower()

    found = False

    for contact in contacts:
        if (keyword in contact["name"].lower() or
                keyword in contact["phone"]):

            print("\n Contact Found")
            print("Name    :", contact["name"])
            print("Phone   :", contact["phone"])
            print("Email   :", contact["email"])
            print("Address :", contact["address"])

            found = True

    if not found:
        print(" Contact Not Found!")

def update_contact():
    print("\n===== UPDATE CONTACT =====")

    phone = input("Enter Phone Number of Contact: ")

    for contact in contacts:

        if contact["phone"] == phone:

            print("\nCurrent Details:")
            print(contact)

            contact["name"] = input("Enter New Name: ")
            contact["phone"] = input("Enter New Phone: ")
            contact["email"] = input("Enter New Email: ")
            contact["address"] = input("Enter New Address: ")

            print("\n Contact Updated Successfully!")
            return

    print(" Contact Not Found!")

def delete_contact():
    print("\n===== DELETE CONTACT =====")

    phone = input("Enter Phone Number: ")

    for contact in contacts:

        if contact["phone"] == phone:

            contacts.remove(contact)

            print("\n Contact Deleted Successfully!")
            return

    print(" Contact Not Found!")
while True:

    print("\n================================")
    print("     CONTACT MANAGEMENT SYSTEM")
    print("================================")

    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("\nEnter Your Choice: ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        update_contact()

    elif choice == "5":
        delete_contact()

    elif choice == "6":
        print("\nThank You For Using Contact Management System!")
        break

    else:
        print("\n Invalid Choice! Please Try Again.")