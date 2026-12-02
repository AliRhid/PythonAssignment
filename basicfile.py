import os
import platform
print("1. Show system python information")
print("2. Show system information")
print("3. Exit the program")
print()
while True:
    answer = input("What would you like to do? ")
    if answer == "1":
      print(f"Python Version: {platform.python_version()}")
      print(f"Python Implementation: {platform.python_implementation()}")
    elif answer == "2":
      print(f"OS: {platform.system()} {platform.release()}")
      print(f"OS Version: {platform.version()}")
      print(f"Architecture: {platform.machine()}")
      print(f"Processor: {platform.processor()}")
      print(f"Hostname: {platform.node()}")
      print(f"CPU Cores: {os.cpu_count()}")
      print(f"Current User: {os.getlogin()}")
      print(f"Current Directory: {os.getcwd()}")

    elif answer == "3":
      break
