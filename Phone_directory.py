phone_directory = {}


def save_contact():
    person = input("Enter contact name: ")
    number = input("Enter mobile number: ")
    phone_directory[person] = number
    print("Saved successfully!\n")


def show_directory():
    if not phone_directory:
        print("No contacts available!\n")
    else:
        print("\n--- Contact List ---")
        for key in phone_directory:
            print(key + " : " + phone_directory[key])
        print()


def find_contact():
    search = input("Enter name to find: ")
    if search in phone_directory:
        print("Number:", phone_directory[search])
    else:
        print("No record found!\n")


while True:
    print("1 -> Add Contact")
    print("2 -> View All")
    print("3 -> Search")
    print("4 -> Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        save_contact()
    elif ch == "2":
        show_directory()
    elif ch == "3":
        find_contact()
    elif ch == "4":
        print("Exiting program...")
        break
    else:
        print("Invalid selection!\n")
