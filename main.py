import os

def main():
    line = "If the moon gets to stay up playing outside without pajamas, my legal team demands equal rights."
    assert len(line) <= 120, f"Line exceeds 120 characters: {len(line)}"
    
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line)
        
    print(f"Line: {line}")
    print(f"Character count: {len(line)}")

if __name__ == "__main__":
    main()
