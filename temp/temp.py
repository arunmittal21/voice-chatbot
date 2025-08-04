import re

text = "apple,banana;orange:grape"
parts = re.split(r'[,:;]', text)

print(parts)


text = "eat and sleep or code then repeat"
parts = re.split(r'\s+(and|or|then)\s+', text)

print(parts)


parts = re.split(r'\s+(?:and|or|then)\s+', text)
print(parts)
