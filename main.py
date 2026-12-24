from brain.command_handler import handle_command
from memory.memory_manager import (
    memory, 
    save_memory
)
from voice.speech import speak
import subprocess
import threading

print("================================")
print("          F.R.I.D.A.Y.")
print("    Personal AI Assistant")
print("================================")

speak("FRIDAY: Systems online.")
speak("FRIDAY: Good evening. How can I help you?")

def read_errors():
    while True:
        error = listener.stderr.readline().strip()

        if error == "":
            break

        print(error)

listener = subprocess.Popen(
    args=["swift", "voice/swift/listener.swift"],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    text=True
)
thread = threading.Thread(target=read_errors, daemon=True)
thread.start()

while True:
    line = listener.stdout.readline()  # wait for a phrase from Swift

    if line == "":  # the Swift process exited
        break

    user_input = line.strip()
    print("You:", user_input)

    if user_input.lower() == "exit":
        print("FRIDAY: Shutting down. Goodbye!")
        speak("FRIDAY: Shutting down. Goodbye!")
        listener.terminate()
        listener.wait()
        break

    response = handle_command(user_input)
    print(response)
    speak(response)

    if user_input.lower() != "show history":
        memory["history"].append({"user": user_input, "FRIDAY": response})
        save_memory()

    listener.stdin.write("resume\n")  # ready to listen again
    listener.stdin.flush()


    