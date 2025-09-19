def shutdown():
    choice = input("Do you want to shutdown the computer? (yes/no): ").strip().lower()
    if choice == "yes":
        print("Shutting down...")
    elif choice == "no":
        print("Shutdown canceled.")
    else:
        print("Invalid input. Please type 'yes' or 'no'.")

shutdown()