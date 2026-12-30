import re

print(re.search(r"S\d{2}E\d{2}", "Some Show S01E01"))
print(re.search(r"S\d{2}E\d{2}", "Some Show Episode 3"))
print(re.search(r"s\d{2}e\d{2}", "Some Show s01e01"))
print(re.search(r"S\d{1}E\d{1}", "Some Show S1E1"))
