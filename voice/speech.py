import subprocess

def speak(text):
    if text.startswith("FRIDAY:"):
        text = text[len("FRIDAY:"):].strip()
    subprocess.run(["say", "-v", "Samantha", text])



