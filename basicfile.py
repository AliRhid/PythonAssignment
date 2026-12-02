import os
import platform
print("1. Show system python version")
print("2. Show system information")
print("3. Exit the program")
print()
while True:
    answer = input("What would you like to do? ")
    if answer == "1":
      print(f"Python Version: {platform.python_version()}")
    elif answer == "2":
      print(f"OS: {platform.system()} {platform.release()}")
      print(f"Architecture: {platform.machine()}")
      print(f"Hostname: {platform.node()}")
    elif answer == "3":
      break
