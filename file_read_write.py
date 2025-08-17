
with open("input.txt", "r") as infile:
    content = infile.read()

modified_content = content.title()

with open("output.txt", "w") as outfile:
    outfile.write("----- MODIFIED TEXT -----\n")
    outfile.write(modified_content)

print("✅ File has been read and modified text saved to output.txt")
