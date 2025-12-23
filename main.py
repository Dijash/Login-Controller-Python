from system import System

system = System()
passwd = 'helloworld'
max = 5
while True:
    userSelector = int(input("Enter 1 to select Admin Panel & 2 to select User Panel & 3 to exit\n"))
    if userSelector == 1:
        enteredPasswd = input("Enter the password: ")
        while max > 0:   
            if enteredPasswd == passwd:
                print("\n--- ADMIN PANEL ---")
                print("1. Add User")
                print("2. Delete User")
                print("3. Rename User")
                print("4. Exit")
                choice = int(input("Enter your choice: "))
                
                if choice == 1:
                    name = input("Enter the username: ")
                    system.addUser(name)
                elif choice == 2:
                    name = input("Enter the username to delete: ")
                    system.deleteUser(name)
                elif choice == 3:
                    old_name = input("Enter the previous username: ")
                    new_name = input("Enter the new username: ")
                    confirmation = input("Would you like to confirm the changes? y/n: ")
                    if confirmation == 'y':
                        system.rename_user(old_name,new_name)
                    else:
                        break
                elif choice == 4:
                    print("Exited successfully")
                    break
                else:
                    print("Invalid Selection")
            else:
                max = max -1
                print(f"Invalid password total {max} tries remaining")
                if max == 0:
                    print("All tries finished\nYou are locked out now!")
                    exit()
            
    elif userSelector == 2:
        print("\n--- USER PANEL ---")
        print("1. Add User")
        print("2. Rename User")
        print("3. Exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            name = input("Enter the username: ")
            system.addUser(name)
        elif choice == 2:
            old_name = input("Enter the previous username: ")
            new_name = input("Enter the new username: ")
            confirmation = input("Would you like to confirm the changes? y/n: ")
            if confirmation == 'y':
                system.rename_user(old_name,new_name)
            else:
                break
        elif choice == 3:
            print("Exited successfully")
            break
        else:
            print("Invalid Selection")
            break
    elif userSelector == 3:
        print("Exited successfully")
        break
    else:
        print("Invalid Selection")
           
                 
            

