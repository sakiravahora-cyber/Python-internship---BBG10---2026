#1
lines_to_write = [
    "I want to build strong problem-solving habits with Python.\n",
    "I want to write clean and easy-to-read scripts for daily tasks.\n",
    "I want to gain confidence in working with data and files.\n",
]

with open("my_story.txt", "w", encoding="utf-8") as file:
    file.writelines(lines_to_write)

print("my_story.txt created with three lines.")

#2
with open("my_story.txt", "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        clean_line = line.rstrip("\n")
        print(f"Line {line_number}: {clean_line} | Length: {len(clean_line)}")
        
#3
with open("my_story.txt", "a", encoding="utf-8") as file:
    file.write("2026-07-22\n")

# Verify that previous lines are still present along with the appended line
with open("my_story.txt", "r", encoding="utf-8") as file:
    print("Updated file contents:")
    print(file.read())
    
#4
# First create a sample input.txt if it does not already exist
with open("input.txt", "w", encoding="utf-8") as sample_file:
    sample_file.write("First line of input.\nSecond line of input.\n")

# Read from input.txt and write to copy.txt
with open("input.txt", "r", encoding="utf-8") as source_file:
    data = source_file.read()

with open("copy.txt", "w", encoding="utf-8") as target_file:
    target_file.write(data)

print("Copied contents from input.txt to copy.txt successfully.")

#5
filename = "my_story.txt"

with open(filename, "r", encoding="utf-8") as file:
    text = file.read()

words = text.split()
print(f"Total number of words"
      )