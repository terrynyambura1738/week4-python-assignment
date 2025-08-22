"""
This program reads a file, modifies its contents, 
and writes the result to a new file.

Error Handling Lab 
It asks the user for a filename and handles errors 
if the file doesn’t exist or can’t be read.
"""

def modify_content(text):
    """
    Modify the file content.
    Example: Convert text to uppercase.
    You can change this function to perform other modifications.
    """
    return text.upper()


try:
    # Ask the user for the input filename
    input_file = input("Enter the name of the file to read: ")

    # Try opening and reading the file
    with open(input_file, "r") as f:
        content = f.read()

    # Modify the content
    modified_content = modify_content(content)

    # Define output file
    output_file = "modified_" + input_file

    # Write modified content to a new file
    with open(output_file, "w") as f:
        f.write(modified_content)

    print(f"✅ File processed successfully. Modified file saved as: {output_file}")

except FileNotFoundError:
    print("❌ Error: The file you entered does not exist.")
except PermissionError:
    print("❌ Error: You don’t have permission to read this file.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")
