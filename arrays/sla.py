import os

while(999):
    pastas = [
        r"C:\Windows",
        r"C:\Program Files",
        r"C:\Users",
        r"C:\Windows\Temp",
        r"C:\ProgramData",
        r"C:\Users\Public",
        r"C:\Windows\Fonts",
        r"C:\Windows\Logs"
    ]

    for pasta in pastas:
        if os.path.exists(pasta):
            os.startfile(pasta)