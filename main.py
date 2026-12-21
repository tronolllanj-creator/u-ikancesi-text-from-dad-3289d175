# Standard library imports
import os
import sys

# Exact text constant as specified
TEXT = "Ceiling drip confirmed. If it hits the stereo receiver I am writing you out of the will. Dad."


def main():
    # Determine output directory from environment or default to /output
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    
    # Build content with a single trailing newline
    content = TEXT + "\n"
    
    # Validate content according to rules
    if not (1 <= len(content) <= 160 and content.strip()):
        raise ValueError("Content validation failed")
        
    # Create main output directory if it does not exist
    os.makedirs(out_dir, exist_ok=True)
    
    # Write entry.txt to the main output directory
    main_path = out_dir + os.sep + "entry.txt"
    with open(main_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best-effort write to /output/entry.txt if out_dir is different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    # Print output path and character count
    print(f"{main_path} {len(content)}")


if __name__ == "__main__":
    main()
