import re

match = re.search(r"S(\d{2})E(\d{2})", "Some Show S02E05")
print(match.group(1))
print(match.group(2))
