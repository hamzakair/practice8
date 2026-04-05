from connect import connect

def menu():
    print("\n--- PHONEBOOK ---")
    print("1. Add / Update contact")
    print("2. Search contacts")
    print("3. Show all contacts")
    print("4. Pagination")
    print("5. Insert many contacts")
    print("6. Delete contact")
    print("0. Exit")


def main():
    conn = connect()
    cur = conn.cursor()

    while True:
        menu()
        choice = input("Choose: ")

        # 🔁 Add / Update
        if choice == "1":
            name = input("Name: ")
            phone = input("Phone: ")
            cur.execute("CALL upsert_contact(%s, %s)", (name, phone))
            conn.commit()
            print("Saved!")

        # 🔍 Search
        elif choice == "2":
            pattern = input("Search: ")
            cur.execute("SELECT * FROM search_contacts(%s)", (pattern,))
            rows = cur.fetchall()
            print("Result:")
            for r in rows:
                print(r)

        # 📄 Show all
        elif choice == "3":
            cur.execute("SELECT * FROM contacts")
            rows = cur.fetchall()
            print("All contacts:")
            for r in rows:
                print(r)

        # 📑 Pagination
        elif choice == "4":
            limit = int(input("Limit: "))
            offset = int(input("Offset: "))
            cur.execute(
                "SELECT * FROM get_contacts_paginated(%s, %s)",
                (limit, offset)
            )
            rows = cur.fetchall()
            print("Page:")
            for r in rows:
                print(r)

        # 📥 Bulk insert
        elif choice == "5":
            n = int(input("How many contacts: "))
            names = []
            phones = []

            for i in range(n):
                name = input(f"Name {i+1}: ")
                phone = input(f"Phone {i+1}: ")
                names.append(name)
                phones.append(phone)

            cur.execute(
                "CALL insert_many_contacts(%s, %s)",
                (names, phones)
            )
            conn.commit()
            print("Bulk insert done!")

        # 🗑 Delete
        elif choice == "6":
            value = input("Enter name or phone: ")
            cur.execute("CALL delete_contact(%s)", (value,))
            conn.commit()
            print("Deleted!")

        # ❌ Exit
        elif choice == "0":
            break

        else:
            print("Invalid choice")

    cur.close()
    conn.close()


if __name__ == "__main__":
    main()