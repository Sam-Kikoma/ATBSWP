import re

# 1. Import re module
# 2. Pass the regex string to re.compile() to get a pattern object
# 3. Pass the text tring to the Pattern object's search() mthod to get a Match obj
# 4. Call the Match obj's group() method to get the string of the matched text
phone_num_pattern_obj = re.compile(r"\d{3}-\d{3}-\d{4}")
match_obj = phone_num_pattern_obj.search("My number is 444-444-4242.")
print(match_obj.group())

# Grouping with parentheses
phone_re = re.compile(r"(\d\d\d)-(\d\d\d-\d\d\d\d)")
mo = phone_re.search("My phone number is 412-231-3451.")
print("---Grouping---")
print(mo.group(1))  # returns first group
print(mo.group(2))  # return second group
print(mo.group(0))  # returns both groups or alternatively mo.group()
print(mo.groups())  # returns both groups

# Escape characters
print("---Escape characters---")
pattern = re.compile(r"(\(\d\d\d\)) (\d\d\d-\d\d\d\d)")
escaped = pattern.search("My phone number is (415) 555-2424.")
print(escaped.group())
