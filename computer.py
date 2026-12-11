import subprocess
import os


def list_folders():
    home = os.path.expanduser("~")

    for item in os.listdir(home):
        path = os.path.join(home, item)

        if os.path.isdir(path):
            print(item)


def open_folder(name):

    home = os.path.expanduser("~")

    for item in os.listdir(home):
        path = os.path.join(home, item)

        if os.path.isdir(path):
            if name.lower() in item.lower():
                return path
        
    return None



def open_program(name):

    name = name.lower()

    print("Verity: Searching for", name)

    result = subprocess.run(
        [
            "powershell",
            "-Command",
            f"Get-StartApps | Where-Object {{$_.Name -like '*{name}*'}} | Select-Object -First 1 -ExpandProperty AppID"
        ],
        capture_output=True,
        text=True
    )

    app_id = result.stdout.strip()

    if app_id:

        print("Verity: Opening", name)

        subprocess.Popen(
            ["explorer.exe", f"shell:AppsFolder\\{app_id}"]
        )

        return True
    
    else:
        print("Verity: I couldn't find that app.")
        
        return False


if __name__ == "__main__":
    list_folders()

if __name__ == "__main__":
    result = open_folder("d")

    if result:
        print("Found:", result)
    else:
        print("Folder not found")