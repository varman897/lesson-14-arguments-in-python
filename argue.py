import os

def shutdown():
    confirm = input("Do you want to shut down your computer? (yes/no): ")

    if confirm.lower() == "yes":
        os.system("shutdown /s /t 1")   
    else:
        print("Shutdown cancelled.")

shutdown()