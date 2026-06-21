import os

replacements = {
    "shantanu Jadhav": "shantanu Jadhav",
    "Shantanu58-tech": "Shantanu58-tech",
    "shantanujadhav634@gmail.com": "shantanujadhav634@gmail.com",
    "shantanujadhav634@gmail.com": "shantanujadhav634@gmail.com",
    "shantanujadhav634@gmail.com": "shantanujadhav634@gmail.com",
    "Vishwakarma Institute of Technology Pune": "Vishwakarma Institute of Technology Pune",
    "at": "at",
    "shantanu-jadhav": "shantanu-jadhav"
}

def clean_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    new_content = content
    for old, new in replacements.items():
        new_content = new_content.replace(old, new)
        
    if new_content != content:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"Updated {file_path}")

for root, dirs, files in os.walk("."):
    # Skip .git and poppler as it has CMap files
    if ".git" in root or "poppler" in root:
        continue
    for file in files:
        if file.endswith(".py") or file.endswith(".md") or file.endswith(".html") or file.endswith(".txt"):
            clean_file(os.path.join(root, file))

print("Cleanup complete.")
