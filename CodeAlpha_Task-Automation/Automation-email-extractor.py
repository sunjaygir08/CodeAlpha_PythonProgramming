import re  #regex library this tool uuse to recoginize the email 
import sys

def extract_emails(input_file, output_file):
    print("=== Email Extractor Script ===")
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found.")
        return
# this will find the email formate from the file
    emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)
    # Remove duplicates and sort 
    unique_emails = sorted(set(emails))

    if unique_emails:
        with open(output_file, "w", encoding="utf-8") as f:
            for email in unique_emails:
                f.write(email + "\n")
        print(f"Extracted {len(unique_emails)} unique emails and saved to '{output_file}'")
    else:
        print("No email addresses found in the input file.")

if __name__ == "__main__":
    # Optional: Allow custom file names via command-line arguments
    input_file = "input.txt"
    output_file = "emails.txt"
    if len(sys.argv) > 1:
        input_file = sys.argv[1]
    if len(sys.argv) > 2:
        output_file = sys.argv[2]
    extract_emails(input_file, output_file)
