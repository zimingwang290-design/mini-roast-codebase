"""This program writes a one-line codebase roast to entry.txt for a make.fun contest entry."""

import os

ENTRY_TEXT = "Half the business logic lives inside an undocumented stored procedure named sp_Fix_Temp_Final_v2 that crashes if you run it on a Tuesday."

def main():
    assert 1 <= len(ENTRY_TEXT) <= 180, 'entry must be 1 to 180 characters'
    assert ENTRY_TEXT.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, "entry.txt")
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(file_path, 0o644)
    print(len(ENTRY_TEXT))

if __name__ == "__main__":
    main()
