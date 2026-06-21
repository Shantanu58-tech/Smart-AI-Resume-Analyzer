import os

files_to_clean = [
    "README.md",
    ".github/CODE_OF_CONDUCT.md",
    ".github/CONTRIBUTING.md",
    ".github/FUNDING.yml"
]

for file_path in files_to_clean:
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        
        content = content.replace("Shantanu58-tech", "Open-Source")
        content = content.replace("shantanu Jadhav", "Open Source Contributor")
        content = content.replace("shantanujadhav634@gmail.com", "shantanujadhav634@gmail.com")
        content = content.replace("het81857", "opensource")
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Cleaned {file_path}")
