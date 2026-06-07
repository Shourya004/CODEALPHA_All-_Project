import re


input_file = "input.txt"
output_file = "emails.txt"

# Read the text file
with open(input_file, "r", encoding="utf-8") as file:
    text = file.read()

# Extract email addresses
emails = re.findall(
    r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',
    text
)


unique_emails = list(dict.fromkeys(emails))

# Save emails to a new file
with open(output_file, "w", encoding="utf-8") as file:
    for email in unique_emails:
        file.write(email + "\n")

print(f"Found {len(unique_emails)} unique email(s).")
print(f"Saved to {output_file}")