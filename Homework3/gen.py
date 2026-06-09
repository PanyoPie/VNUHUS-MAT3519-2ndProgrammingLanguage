import os
from os.path import join, exists
import shutil

script_path = os.path.abspath(__file__)
script_directory = os.path.dirname(script_path)

s = """- 73. Set Matrix Zeroes
https://leetcode.com/problems/set-matrix-zeroes/description/
- 79. Word Search
https://leetcode.com/problems/word-search/description/
- 97. Interleaving String
https://leetcode.com/problems/interleaving-string/description/
- 93. Restore IP Addresses
https://leetcode.com/problems/restore-ip-addresses/description/
- 134. Gas Station
https://leetcode.com/problems/gas-station/description/"""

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