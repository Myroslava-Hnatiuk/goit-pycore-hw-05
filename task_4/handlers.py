def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except (KeyError, ValueError, IndexError):
            return "Enter the argument for the command."
    return inner

@input_error
def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args
    
@input_error
def add_contact(args, contacts):
    name, phone = args
    try:
        phone = int(phone)
        contacts[name] = phone
        return "Contact added."
    except ValueError:
        return "Phone number must be a number."
  
@input_error
def change_contact(args, contracts):
    name, phone = args
    try:
        phone = int(phone)
        if name in contracts:
            contracts[name] = phone
            return "Contact updated."
        else:
            return "Contact is not found"
    except ValueError:
        return "Phone number must be a number."
  

@input_error
def show_phone(args, contacts): 
    name = args[0]
    if name in contacts:
        return contacts[name]
    else:
        return "Contact is not found"
    
@input_error
def show_all(contacts): 
    result = []
    for name, phone in contacts.items():
        result.append(f"{name}: {phone}")
    return "\n".join(result)

