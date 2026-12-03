def menu (library):
    open_menu = True
    while open_menu:
        print(
            "\nMenu of the program:\n"
            "0 - Exit\n"
            )
        selector = input("Please select an option: ").strip()
        if selector == "0":
            open_menu = False   
        else:
            print("Please provide a valid option!")     