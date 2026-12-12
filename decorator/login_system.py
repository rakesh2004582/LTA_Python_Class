
import json


# Read and write JSON using r+ mode
def handle_data(data=None):

    try:
        with open("user.json", "r+") as file:

            if data is None:
                return json.load(file)

            file.seek(0)
            json.dump(data, file, indent=4)
            file.truncate()

    except FileNotFoundError:
        print("User file not found!")
        return []

    except json.JSONDecodeError:
        print("Invalid JSON file!")
        return []


# Check whether user is already logged in
def login_required(func):

    def wrapper(*args, **kwargs):

        try:
            data = handle_data()
            token = input("Enter your token: ")

            for user in data:

                if user.get("token") == token and token:

                    print("Authentication successful!")
                    return func(user, *args, **kwargs)

            print("Invalid token! Please login first.")

        except Exception as e:
            print("Error:", e)

    return wrapper


# Login function
def login():

    data = handle_data()

    username = input("Enter username: ")
    password = input("Enter password: ")

    for user in data:

        if user["username"] == username:

            if user["password"] == password:

                token =  username+password

                user["token"] = token

                handle_data(data)

                print("\nLogin successful!")
                print("Your token:", token)

                return

            else:
                print("Incorrect password!")
                return

    print("User not found!")


# Protected function
@login_required
def show_details(user):

    print("\nUSER DETAILS")
    print("=" * 25)

    print("Name:", user["name"])
    print("Email:", user["email_id"])
    print("Phone:", user["phone_no"])

    print("=" * 25)


# Logout function
def logout():

    data = handle_data()
    token = input("Enter your token: ")

    for user in data:

        if user.get("token") == token and token:

            user["token"] = None

            handle_data(data)

            print("Logout successful!")
            return

    print("Invalid token!")


# Menu
def menu():

    print("\n" + "=" * 30)
    print("1. Login")
    print("2. Show Details")
    print("3. Logout")
    print("4. Exit")
    print("=" * 30)


# Main program
while True:

    try:

        menu()

        choice = int(input("Enter your choice: "))

        if choice == 1:
            login()

        elif choice == 2:
            show_details()

        elif choice == 3:
            logout()

        elif choice == 4:
            print("Thank you for using our application!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number!")

    except KeyboardInterrupt:
        print("\nApplication closed!")
        break
