def start_reminders():
    while True:
        value = input("👉 Enter number of people to send reminder email: ")
        if value.isdigit():
            n = int(value)
            break
        else:
            print("❌ Please enter a valid number!")

    people = []

    for i in range(n):
        print(f"\n👤 Person {i+1}")
        name = input("Enter name: ")
        email = input("Enter email: ")
        people.append((name, email))

    print("\n📨 Sending Reminder Emails...\n")
    for name, email in people:
        print(f"✅ Reminder email sent to {name} ({email})")
