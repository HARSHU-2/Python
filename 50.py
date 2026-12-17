import re
# test = "My contact number is 9876543210"
# results = re.

# Meta characters and their usage
# Basic character matching
text = "Python is powerful"
print(re.findall("Python", text))
print(re.findall("power", text))

# understanding repeatating characters
text = "a aa aaa aaaa bab abb"
print(re.findall(r'a*', text))
print(re.findall(r'a+', text))
print(re.findall(r'a?', text))

# Character classes
text = "Python123 Java456 C++"
print(re.findall(r'[A-Z]', text))
print(re.findall(r'[0-9]', text))
print(re.findall(r'[A-ZA-z]+', text))

# Grouping and alternation
text = "I like Python and Java"
pattern = r"Python|Java|I"
print(re.findall(pattern, text))

# Grouping example:
text = "2025-12-16"
pattern = r"(\d{4})-(\d{2})-(\d{2})"
result = re.search(pattern, text)
if result:
    print(result.group(0))
    print(result.group(1))
    print(result.group(2))
    print(result.group(3))

# Technique 1: Word boundaries
text = "cat category scatter cat"
print(re.findall(r'\bcat\b', text))
# This matches the complete word cat, not category or scatter.

# Technique 2: Greedy and non-greedy matching
text = "<p>Hello</p><p>World</p>"
print(re.findall(r'<.*>', text))
print(re.findall(r'<.*?>', text))

# Technique 3: Case-insensitive matching
text = "Python PYTHON python"
print(re.findall(r'python', text, re. IGNORECASE))


text = "Python is easy. Python is powerful."
# Search
print(re.search(r'Python', text))
# Find all
print(re.findall(r'Python', text))
# Replace
print(re.sub(r'Python', 'Java', text))
# Split
print(re.split(r'\s+', text))
