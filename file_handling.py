def read_and_write_file(input_file, output_file):
    try:
        with open(input_file, "r") as infile:
            content = infile.read()

        # Modify content: make it uppercase
        modified_content = content.upper()

        with open(output_file, "w") as outfile:
            outfile.write(modified_content)

        print(f"Modified content has been written to {output_file}")

    except FileNotFoundError:
        print("Error: The file does not exist.")
    except PermissionError:
        print("Error: You don’t have permission to read/write this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# Ask the user for a filename
filename = input("Enter the filename to read: ")
output_filename = "output.txt"

read_and_write_file(filename, output_filename)
