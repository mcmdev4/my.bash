import os
import shlex
import time
import subprocess
import sys
import shutil

print("""
 ██████   ██████               ███████████                    █████     
░░██████ ██████               ░░███░░░░░███                  ░░███      
 ░███░█████░███  █████ ████    ░███    ░███  ██████    █████  ░███████  
 ░███░░███ ░███ ░░███ ░███     ░██████████  ░░░░░███  ███░░   ░███░░███ 
 ░███ ░░░  ░███  ░███ ░███     ░███░░░░░███  ███████ ░░█████  ░███ ░███ 
 ░███      ░███  ░███ ░███     ░███    ░███ ███░░███  ░░░░███ ░███ ░███ 
 █████     █████ ░░███████  ██ ███████████ ░░████████ ██████  ████ █████
░░░░░     ░░░░░   ░░░░░███ ░░ ░░░░░░░░░░░   ░░░░░░░░ ░░░░░░  ░░░░ ░░░░░ 
                  ███ ░███                                              
                 ░░██████                                               
                  ░░░░░░                                              
""")

def app():
    while True:
        try:
            uimp = input(f"{os.getcwd()} $ ")
        except (EOFError, KeyboardInterrupt):
            print("\nExiting...")
            break

        try:
            params = shlex.split(uimp)
        except ValueError as e:
            print(f"Syntax error: {e}")
            continue

        if not params:
            continue

        cmd = params[0].lower()
        args = params[1:]

        if cmd == "echo":
            print(" ".join(args))

        elif cmd == "exit":
            print("Exiting...")
            time.sleep(1)
            break

        elif cmd == "destroy":
            break

        elif cmd == "ls":
            target = args[0] if args else os.getcwd()
            try:
                for item in os.listdir(target):
                    print(item)
            except FileNotFoundError:
                print(f"Directory '{target}' not found.")

        elif cmd == "mkdir":
            if args:
                os.makedirs(args[0], exist_ok=True)
                print(f"Directory '{args[0]}' created.")
            else:
                print("Usage: mkdir [directory_name]")

        elif cmd == "mkf":
            if args:
                with open(args[0], 'w'):
                    pass
                print(f"File '{args[0]}' created.")
            else:
                print("Usage: mkf [file_name]")

        elif cmd == "rm":
            if args:
                try:
                    os.remove(args[0])
                    print(f"File '{args[0]}' removed.")
                except FileNotFoundError:
                    print(f"File '{args[0]}' not found.")
                except IsADirectoryError:
                    print(f"'{args[0]}' is a directory. Use 'rmvdir' instead.")
            else:
                print("Usage: rm [file_name]")

        elif cmd == "rmvdir":
            if args:
                try:
                    os.rmdir(args[0])
                    print(f"Directory '{args[0]}' removed.")
                except FileNotFoundError:
                    print(f"Directory '{args[0]}' not found.")
                except OSError:
                    print(f"Directory '{args[0]}' is not empty.")
            else:
                print("Usage: rmvdir [directory_name]")

        elif cmd == "cd":
            target = args[0] if args else os.path.expanduser("~")
            try:
                os.chdir(target)
            except FileNotFoundError:
                print(f"Directory '{target}' not found.")
            except NotADirectoryError:
                print(f"'{target}' is not a directory.")
            except PermissionError:
                print(f"Permission denied to access '{target}'.")

        elif cmd == "pwd":
            print(os.getcwd())

        elif cmd == "ostype":
            print(os.name)

        elif cmd == "whoami":
            try:
                print(os.getlogin())
            except OSError:
                print(os.environ.get("USER") or os.environ.get("USERNAME"))

        elif cmd == "winano":
            if not args:
                print("Usage: winano [file_name]")
                continue
            print("Press Ctrl+D (Linux/Mac) or Ctrl+Z then Enter (Windows) to save and exit:")
            content = sys.stdin.read()
            with open(args[0], "w") as f:
                f.write(content)
            print("Saved successfully.")

        elif cmd == "mv":
            if len(args) >= 2:
                try:
                    shutil.move(args[0], args[1])
                    print(f"Successfully moved '{args[0]}' to '{args[1]}'.")
                except FileNotFoundError:
                    print(f"Source path '{args[0]}' not found.")
                except Exception as e:
                    print(f"Error moving: {e}")
            else:
                print("Usage: mv [source] [destination]")

        elif cmd == "cp":
            if len(args) >= 2:
                try:
                    if os.path.isdir(args[0]):
                        shutil.copytree(args[0], args[1])
                    else:
                        shutil.copy2(args[0], args[1])
                    print(f"Successfully copied '{args[0]}' to '{args[1]}'.")
                except FileNotFoundError:
                    print(f"Source path '{args[0]}' not found.")
                except FileExistsError:
                    print(f"Destination path '{args[1]}' already exists.")
                except Exception as e:
                    print(f"Error copying: {e}")
            else:
                print("Usage: cp [source] [destination]")

        elif cmd == "runsh":
            if args:
                if os.path.isfile(args[0]):
                    subprocess.run(["bash", args[0]])
                else:
                    print(f"Script '{args[0]}' not found.")
            else:
                print("Usage: runsh [script_path]")

        elif cmd == "help":
            print("""
Available commands:
  echo [text]           - Prints the specified text to the console.
  ls [dir]              - Lists the contents of the current or specified directory.
  mkdir [dir_name]      - Creates a new directory.
  mkf [file_name]       - Creates a new empty file.
  rm [file_name]        - Removes the specified file.
  rmvdir [dir_name]     - Removes an empty directory.
  cd [dir_path]         - Changes the current directory (defaults to home).
  pwd                   - Prints the current working directory.
  mv [src] [dst]        - Moves or renames a file or directory.
  cp [src] [dst]        - Copies a file or directory.
  winano [file_name]    - Opens a simple terminal text writer.
  runsh [script]        - Runs a bash script file.
  ostype                - Displays the operating system type.
  whoami                - Displays the current user name.
  help                  - Displays this help message.
  exit / destroy        - Exits My.Bash.
            """)

        else:
            try:
                subprocess.run(params)
            except FileNotFoundError:
                print(f"Command '{cmd}' not recognized.")

if __name__ == "__main__":
    app()
