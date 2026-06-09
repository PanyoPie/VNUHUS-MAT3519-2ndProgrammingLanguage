import os
from os.path import join, exists
import shutil

script_path = os.path.abspath(__file__)
script_directory = os.path.dirname(script_path)

s = """- 116. Populating Next Right Pointers in Each Node
https://leetcode.com/problems/populating-next-right-pointers-in-each-node/description/
- 113. Path Sum II
https://leetcode.com/problems/path-sum-ii/description/
- 131. Palindrome Partitioning
https://leetcode.com/problems/palindrome-partitioning/description/
- 174. Dungeon Game
https://leetcode.com/problems/dungeon-game/description/
- 200. Number of Islands
https://leetcode.com/problems/number-of-islands/description/
- 273. Integer to English Words
https://leetcode.com/problems/integer-to-english-words/description/
- 289. Game of Life
https://leetcode.com/problems/game-of-life/description/
- 299. Bulls and Cows
https://leetcode.com/problems/bulls-and-cows/description/
- 319. Bulb Switcher
https://leetcode.com/problems/bulb-switcher/description/
- 343. Integer Break
https://leetcode.com/problems/integer-break/description/"""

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