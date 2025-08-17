

filename = input("Enter the filename to read: ")

try:
    with open(filename, "r") as file:
        content = file.read()
        print("\n✅ File Contents:\n")
        print(content)

except FileNotFoundError:
    print("❌ Error: The file does not exist. Please check the name and try again.")

except PermissionError:
    print("❌ Error: You don’t have permission to read this file.")

except Exception as e:
    print(f"⚠️ An unexpected error occurred: {e}")
