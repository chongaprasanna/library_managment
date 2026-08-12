from project.reminders import start_reminders

books = []

if __name__ == "__main__":
    print("✅ Library System Started")

    while True:
        print("\n📚 Library Menu")
        print("1. Add Book")
        print("2. View Books")
        print("3. Send Reminder Emails")
        print("4. Exit")

        choice = input("👉 Enter your choice: ")

        if choice == "1":
            title = input("Enter book name: ")
            books.append(title)
            print(f"✅ '{title}' added.")

        elif choice == "2":
            if books:
                print("📖 Books in Library:")
                for b in books:
                    print("-", b)
            else:
                print("📭 No books yet.")

        elif choice == "3":
            start_reminders()
            print("👋 Program finished after sending reminders.")
            break   # 🔴 THIS STOPS REPEATING

        elif choice == "4":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice, try again!")
