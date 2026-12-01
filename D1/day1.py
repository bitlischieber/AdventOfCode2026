
from collections import Counter

# Load entries from file
with open("input.txt", "r", encoding="utf-8") as file:
  entries = [line.strip() for line in file if line.strip()]

# Sort entries
entries.sort()

# Count identical entries
counts = Counter(entries)

# Display the 3 most frequent entries
product = 1
print("Top 3 most frequent entries:")
for value, count in counts.most_common(3):
   print(f" {value}: {count}")
   product = product * int(value)
print(f" product: {product}")
product = 1

print("Least 3 frequent entries:")
for value, count in counts.most_common()[:-4:-1]:
  print(f" {value}: {count}")
  product = product * int(value)
print(f" product: {product}")


