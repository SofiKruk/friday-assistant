from memory.memory_manager import (
    save_name,
    get_name,
    save_preference,
    get_preference,
    get_all_preferences,
    remove_preference,
    get_history
)

def handle_command(message):
    commands = [
        "hello",
        "how are you",
        "what is your name",
        "my name is <name>",
        "what is my name",
        "my favorite <thing> is <value>",
        "what is my favorite <thing>",
        "delete my favorite <thing>",
        "show preferences",
        "show history",
        "help",
        "exit",
    ]
    message = message.lower().strip()
    if message == "hello":
        return "FRIDAY: Hello! How can I assist you?"
    elif message == "how are you":
        return "FRIDAY: All systems operational."
    elif message == "what is your name":
        return "FRIDAY: I am FRIDAY, your personal AI assistant."
    elif message == "help":
        return f"FRIDAY: Here are the commands I understand:\n-" + "\n-".join(commands)
    elif message == "what is my name":
        return get_name()
    elif message.startswith("my name is "):
        name = message[11:].title()
        return save_name(name)
    elif message.startswith("my favorite ") and " is " in message:
        parts = message.split(" is ", 1)
        category = parts[0][3:]
        value = parts[1].strip()
        return save_preference(category, value)
    elif message.startswith("what is my favorite "):
        category = message[11:]
        return get_preference(category)
    elif message == "show preferences":
        return get_all_preferences()
    elif message.startswith("delete my"):
        parts = message.split()
        category = " ".join(parts[2:])
        return remove_preference(category)
    elif message == "show history":
        return get_history()
    else:
        return "FRIDAY: I don't know how to respond to this yet."

