#Ayden
#CMP 131
#11
#1
#Text File Operations
#12/4
def main():
    print("TEXT FILE OPERATIONS PROGRAM")
    original_content = input("Enter the content you want to write to the file:\n")
    with open("my_file.txt", "w") as file:
        file.write(original_content)
    with open("my_file.txt", "r") as file:
        file_content = file.read()
    print("\nOriginal File Content:")
    print(file_content)
    additional_content = input("\nEnter additional content to append to the file:\n")
    with open("my_file.txt", "a") as file:
        file.write("\n" + additional_content)
    with open("my_file.txt", "r") as file:
        updated_content = file.read()
    print("\nUpdated File Content:")
    print(updated_content)
    print("\nThe file operations were completed successfully.")
main()
