import json
import os

memory = {
    "user": {
        "name": None,
        "language": None
    },
    "preferences":{},
    "history": [],
    "facts": []
}


memory_folder = os.path.dirname(__file__)
project_folder = os.path.dirname(memory_folder)
memory_file = os.path.join(project_folder, "memory.json")


def save_memory():
    with open(memory_file, "w") as file:
        json.dump(memory, file)

def load_memory():
    global memory
    try:
        with open(memory_file, "r") as file:
            memory = json.load(file)
    except FileNotFoundError:
        with open(memory_file, "w") as file:
            json.dump(memory, file)



def save_name(name):
    memory["user"]["name"] = name
    save_memory()
    return f"FRIDAY: Nice to meet you, {name}" + "\nName saved"


def get_name():
    if memory["user"]["name"] is None:
        return "FRIDAY: I don't know your name yet"
    else:
        return f"FRIDAY: Your name is {memory['user']['name']}"


def save_preference(category, value):
    memory["preferences"][category] = value
    save_memory()
    return f"FRIDAY: I'll remember that your {category} is {value}."

def get_preference(category):
    if category in memory["preferences"]:
        value = memory["preferences"][category]
        return f"FRIDAY: Your {category} is {value}"
    else:
        return f"FRIDAY: I don't know your {category}"

def remove_preference(category):
    if category in memory["preferences"]:
        memory["preferences"].pop(category)
        save_memory()
        return "FRIDAY: Preference deleted."
    else:
        return "FRIDAY: I couldn't find that preference."

def get_all_preferences():
    text = ""
    if not memory["preferences"]:
            return f"I don't know this yet"
    for category,value in memory["preferences"].items():
        text += f"- {category}: {value}\n"
    
    return "FRIDAY: \n" + text

def get_history():
    number = 0
    text = ""
    if not memory["history"]:
        text = "FRIDAY: There isn't any history."
    else:
        for frases in memory["history"][-5:]:
                number += 1
                text += f"{number}. You:{frases['user']}\n   {frases['FRIDAY']}\n"
    return text

def save_fact(fact):
    memory["facts"].append(fact)
    save_memory()


load_memory()
