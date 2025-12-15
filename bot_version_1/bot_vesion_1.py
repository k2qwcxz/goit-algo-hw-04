def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, args

def add_contact(args, contacts):
    name, phone = args
    contacts[name] = phone
    return "Contact added."

def change_contact(args, contacts):
    name, phone = args
    if name in contacts:
        contacts[name] = phone
        return "Contact updated."
    else:
        return f"Error: Contact '{name}' not found."

def show_phone(args, contacts):
    name = args[0]
    if name in contacts:
        return contacts[name]
    else:
        return f"Error: Contact '{name}' not found."
    
def show_all_contacts(contacts):
    if not contacts:
        return "No contacts found."
    
    result = "All contacts:\n"
    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"
    return result.strip()

def main():
    contacts = {}
    print ("Welcome to the Contact Bot!")
    
    while True:
        user_input = input("enter comand:")
        comand, args = parse_input(user_input)
        
        if comand in ["close", "exit", "good bye"]:
            print("Good bye!")
            break
        elif comand == "hello":
            print("How can I help you?")
        elif comand == "add":
            if len(args) ==2:
                print(add_contact(args, contacts))
            else:
                print("Error: Invalid number of arguments for 'add' command.(add [name] [phone])")
        elif comand == "change":
            if len(args) == 2:
                print(change_contact(args, contacts))
            else:
                print("Error: Invalid number of arguments for 'change' command.(change [name] [phone])")
        elif comand == "phone":
            if len(args) == 1:
                print(show_phone(args, contacts))
            else:
                print("Error: Invalid number of arguments for 'phone' command.(phone [name])")
        elif comand == "all":
            print(show_all_contacts(contacts))
        else: 
            print("Error: Unknown command.")

if __name__ == "__main__":
    main()