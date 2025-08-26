
# Create a program that reads a file and writes a modified version to a new file.
with open("readme.md", "r", encoding="utf-8", errors="ignore") as infile:
    data = infile.read()
    with open("readme_modified.md", "w", encoding="utf-8", errors="ignore") as outfile:
        outfile.write(data)

#Ask the user for a filename and handle errors if it doesn’t exist or can’t be read.
filename = input("Enter the filename to read: ")
try:
    with open(filename, "r", encoding="utf-8", errors="ignore") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found.")
except Exception as e:
    print("Error:",e)
