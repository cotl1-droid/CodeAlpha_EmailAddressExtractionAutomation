import re

# Input and output file paths
input_file = "input.txt"   # Replace with your source file
output_file = "emails.txt" # File where extracted emails will be saved

# Read the content of the input.txt file
with open(input_file, "r", encoding="utf-8") as f:
    text = f.read()

# Regular expression pattern for emails
email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

# Find all email addresses
emails = re.findall(email_pattern, text)

# Remove duplicates by converting to a set, then back to a list
unique_emails = list(set(emails))

# Save the emails to the output file
with open(output_file, "w", encoding="utf-8") as f:
    for email in unique_emails:
        f.write(email + "\n")

print(f"Extracted {len(unique_emails)} unique email(s). Saved to {output_file}.")
