# My Solution to Week 4 assignment: File Read & Write Challenge + Error Handling Lab

def read_and_modify_file(input_filename, output_filename):
    '''
    This function reads the content of input_filename,
    modifies it (for e.g., makes text uppercase),
    and writes it into output_filename.
    '''

    default_text = [
        'This is a default text to be added to the file if the file was empty.',
        'Feel free to edit this later.',
        'Python is handling edge cases gracefully!'
    ]

    # Implementing Error Handling
    try:
        # Open and read the input file
        with open(input_filename, 'r') as infile:
            content = infile.readlines()

            # If the file is empty, include the default text
            if not content:
                print(f'⚠️ {input_filename} was empty. Adding default content...')
                content = default_text

        # Example modification: convert text to uppercase
        modified_content = [line.strip().upper() + '\n' for line in content]

        # Writing modified content to new file
        with open(output_filename, 'w') as outfile:
            outfile.writelines(modified_content)
        
        # Printing modifications to console for the user
        print(f'✅ Successfully created {output_filename} with modified content')
        print('\n--- Modified Content ---')
        for line in modified_content:
            print(line, end='')
    
    except FileNotFoundError:
        print(f'❌ Error: The file {input_filename} was not found.')
    except PermissionError:
        print(f'❌ Error: Permission denied for file, {input_filename}.')
    except Exception as e:
        print(f'❌ An unexpected error occured: {e}')

# Implementing the function
print('📂 File Read & Write Demo')
input_file = input('Enter the file name to read: ')
output_file = 'modified' + input_file

read_and_modify_file(input_file, output_file)