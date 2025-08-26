# File Read & Write Challenge

# Open input file and read its contents
with open("input.txt", "r") as infile:
    data = infile.read()

# Modify the content (convert to uppercase in this example)
modified_data = data.upper()

# Write modified content to a new file
with open("output.txt", "w") as outfile:
    outfile.write(modified_data)

print("✅ File has been read, modified, and saved to 'output.txt'")
