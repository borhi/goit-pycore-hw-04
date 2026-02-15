def parse_input(user_input: str) -> tuple:
    """
    Parses the user input string into a command and arguments.

    :param user_input: The string entered by the user.
    :return: A tuple of the command (in lowercase) and arguments.
    """
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


def add_contact(args: list, contacts: dict) -> str:
    """
    Adds a new contact to the dictionary.

    :param args: List of arguments [name, phone].
    :param contacts: Dictionary of contacts.
    :return: A message about the operation result.
    """
    if len(args) < 2:
        return "Error: provide name and phone number."
    name, phone = args[0], args[1]
    contacts[name] = phone
    return "Contact added."


def change_contact(args: list, contacts: dict) -> str:
    """
    Updates the phone number for an existing contact.

    :param args: List of arguments [name, new phone].
    :param contacts: Dictionary of contacts.
    :return: A message about the operation result.
    """
    if len(args) < 2:
        return "Error: provide name and new phone number."
    name, phone = args[0], args[1]
    if name not in contacts:
        return "Error: contact not found."
    contacts[name] = phone
    return "Contact updated."


def show_phone(args: list, contacts: dict) -> str:
    """
    Returns the phone number for a given contact name.

    :param args: List of arguments [name].
    :param contacts: Dictionary of contacts.
    :return: The phone number or an error message.
    """
    if len(args) < 1:
        return "Error: provide contact name."
    name = args[0]
    if name not in contacts:
        return "Error: contact not found."
    return contacts[name]


def show_all(contacts: dict) -> str:
    """
    Returns all saved contacts as a formatted string.

    :param contacts: Dictionary of contacts.
    :return: A string with all contacts or a message if none are saved.
    """
    if not contacts:
        return "No contacts saved."
    return "\n".join(f"{name}: {phone}" for name, phone in contacts.items())


def main():
    """
    Main function of the assistant bot. Processes user input
    and dispatches commands in an infinite loop.
    """
    contacts = {}
    print("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ").strip()
        if not user_input:
            continue

        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break
        elif command == "hello":
            print("How can I help you?")
        elif command == "add":
            print(add_contact(args, contacts))
        elif command == "change":
            print(change_contact(args, contacts))
        elif command == "phone":
            print(show_phone(args, contacts))
        elif command == "all":
            print(show_all(contacts))
        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()
