import os
from os.path import join, exists
import shutil

script_path = os.path.abspath(__file__)
script_directory = os.path.dirname(script_path)

s = """- 1356. Sort Integers by The Number of 1 Bits
https://leetcode.com/problems/sort-integers-by-the-number-of-1-bits/description
- 14. Longest Common Prefix
https://leetcode.com/problems/longest-common-prefix/description
- 20. Valid Parentheses
https://leetcode.com/problems/valid-parentheses/description/
- 15. 3Sum
https://leetcode.com/problems/3sum/description
- 12. Integer to Roman
https://leetcode.com/problems/integer-to-roman/description/
- 17. Letter Combinations of a Phone Number
https://leetcode.com/problems/letter-combinations-of-a-phone-number/description
- 22. Generate Parentheses
https://leetcode.com/problems/generate-parentheses/description/
- 39. Combination Sum
https://leetcode.com/problems/combination-sum/description/
- 38. Count and Say
https://leetcode.com/problems/count-and-say/description/
- 122. Best Time to Buy and Sell Stock II
https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/description/"""

file_extensions = ["py", "txt"]

def create(filename):
  for file_extension in file_extensions:
    directory = join(script_directory, file_extension)
    if not exists(directory):
      os.makedirs(directory)
    
    with open(join(directory, filename + "." + file_extension), "w") as f:
      f.write("")

def copy(filename):
  src = join(script_directory, file_extensions[0], filename + "." + file_extensions[0])
  dst = join(script_directory, file_extensions[1], filename + "." + file_extensions[1])
  out_dst = join(script_directory, filename + "." + file_extensions[0])
  with open(src, "r") as f:
    content = f.read()
  with open(dst, "w") as f:
    f.write(content)
  with open(out_dst, "w") as f:
    f.write(content)

l = s.split("\n")
for i in range(0, len(l), 2):
  elements = l[i].replace("- ", "").replace(".", "").split()
  filename = "_".join(map(lambda x: x.strip(), elements))

  # Create
  # create(filename)

  # Copy
  copy(filename)