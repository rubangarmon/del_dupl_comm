import os

INPUT_FILE_PATH = "input.txt"
OUTPUT_FILE_PATH = "output.txt"

def remove_duplicate_from_file(input_file, output_file):
    unique_lines = set()
    input_len = 0
    output_len = 0
    try:
        with open(input_file, 'r', encoding='utf-8') as infile:
            for line in infile:
                input_len += 1
                stripped_line = line.strip()
                if stripped_line: # Only add non-empty lines
                    unique_lines.add(stripped_line)

        with open(output_file, 'w', encoding='utf-8') as outfile:
            output_len = len(unique_lines)
            for line in sorted(list(unique_lines)):
                outfile.write(line + '\n')

        print(f"Successfully processed '{input_file}'.")
        print(f"Unique entries saved to '{output_file}'.")
        print(f"Input total lines: {input_len}, Output total lines: {output_len}, deleted rows: {input_len - output_len}")
    except FileNotFoundError:
        print(f"Error: The input file '{input_file}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    if not os.path.exists(INPUT_FILE_PATH):
        print(f"Creating a dummy input file: {INPUT_FILE_PATH}")
        with open(INPUT_FILE_PATH, 'w', encoding='utf-8') as f:
            f.write("apple\n")
            f.write("banana\n")
            f.write("apple\n")
            f.write("orange\n")
            f.write("banana\n")
            f.write("grape\n")
            f.write("apple\n")
        print("Dummy file created. You can modify it or create your own")
        print("Please run the script again to process the file")
    else:
        remove_duplicate_from_file(INPUT_FILE_PATH, OUTPUT_FILE_PATH)