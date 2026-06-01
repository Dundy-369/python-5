import os

file_path = input("Enter the file path: ")

try:
    # Check if file exists
    if not os.path.exists(file_path):
        print("File does not exist. Creating a new file...")
        open(file_path, "w").close()

    # Write initial data
    with open(file_path, "w") as file:
        file.write("Welcome to Python File Handling!\n")

    print("Data written successfully.")

    # Append data dynamically
    while True:
        data = input("Enter data to append (type 'exit' to stop): ")

        if data.lower() == "exit":
            break

        with open(file_path, "a") as file:
            file.write(data + "\n")

        print("Data appended successfully.")

    # Read file contents
    print("\n----- File Contents -----")
    with open(file_path, "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("Error: File path not found.")

except PermissionError:
    print("Error: Permission denied to access the file.")

except OSError as e:
    print(f"OS Error: {e}")

except Exception as e:
    print(f"Unexpected Error: {e}")