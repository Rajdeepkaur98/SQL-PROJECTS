import main
while True:
    print("1. Add Candidate")
    print("2. View Candidates")
    print("3. Update Candidate")
    print("4. Delete Candidate")
    print("5. Search Candidate")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        id = input("Enter ID: ")
        name = input("Enter Name: ")
        position = input("Enter Position: ")
        qualification = input("Enter Qualification: ")
        experience = input("Enter Experience: ")
        main.add_candidate(id, name, position, qualification, experience)
        
    elif choice == "2":
        main.view_candidates()

    elif choice == "3":
        update_id = input("Enter ID to update: ")
        name = input("Enter new Name: ")
        position = input("Enter new Position: ")           
        qualification = input("Enter new Qualification: ")
        experience = input("Enter new Experience: ")
        main.update_candidate(update_id, name, position, qualification, experience)

    elif choice == "4":
        delete_id = input("Enter ID to delete: ")
        main.delete_candidate(delete_id)    

    elif choice == "5":
        search_id = input("Enter ID to search: ")
        main.search_candidate(search_id)
    elif choice == "6":
        print("Thankyou.....")
        break
    else:
        print("Invalid choice.")
