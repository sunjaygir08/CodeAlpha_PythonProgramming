import re

print("=== Email Extractor Script ===")

input_file = "input.txt"
output_file = "emails.txt"

with open(input_file, "r") as f:
    text = f.read()

emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)

with open(output_file, "w") as f:
    for email in emails:
        f.write(email + "\n")

print(f"Extracted {len(emails)} emails and saved to {output_file}")
