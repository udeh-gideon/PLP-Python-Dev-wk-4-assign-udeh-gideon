# File Handling Script

This Python program allows users to safely read, modify, and write back to files.  
It accepts a filename as input, handles errors gracefully (such as missing files or permission issues),  
and outputs the modified content into a new file.

---

## Features
- Accepts a user-provided filename.
- Reads the content of the file.
- If the file is empty, adds default sample content.
- Modifies the file content (example: converts text to uppercase).
- Handles errors such as:
  - `FileNotFoundError`
  - `PermissionError`
  - Other unexpected exceptions
- Writes the modified content into a new file named `modified_<filename>`.

---

## Usage

### 1. Clone the Repository
```bash
git clone https://github.com/udeh-gideon/PLP-Python-Dev-wk-4-assign-udeh-gideon.git
cd PLP-Python-Dev-wk-4-assign-udeh-gideon
```

### 2. Run the Script
```bash
python file_handling.py
```

### 3. Input Filename
When prompted, kindly enter the name of th file you want to modify. For example:
```text
Enter the filename: test.txt
```

### 4. Output Filename
You should have an output filename upon successful execution of the script. For e.g: modifiedtest.txt

---

## Error Handling
- If the file does not exist:
```text
Error: The file 'your filename' was not found.
```

- If permission is denied: 
```text
Error: Permission denied for file.
```

- For unexpected issues:
```text
An unexpected error occured: <error message>
```

---

# Acknowledgement
This week 4 assgnment was done in partial fulfilment of the requirements for the PLP-Python Dev Module July 2025 cohort. Big thanks to my amazing instructors.