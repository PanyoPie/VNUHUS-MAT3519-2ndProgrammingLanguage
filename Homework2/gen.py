import os
from os.path import join, exists
import shutil

script_path = os.path.abspath(__file__)
script_directory = os.path.dirname(script_path)

s = """- 42. Trapping Rain Water
https://leetcode.com/problems/trapping-rain-water/description/
- 45. Jump Game II
https://leetcode.com/problems/jump-game-ii/description/
- 53. Maximum Subarray
https://leetcode.com/problems/maximum-subarray/description/
- 55. Jump Game
https://leetcode.com/problems/jump-game/description/
- 62. Unique Paths
https://leetcode.com/problems/unique-paths/description/
- 63. Unique Paths II
https://leetcode.com/problems/unique-paths-ii/description/
- 64. Minimum Path Sum
https://leetcode.com/problems/minimum-path-sum/description/
- 72. Edit Distance
https://leetcode.com/problems/edit-distance/description/
- 85. Maximal Rectangle
https://leetcode.com/problems/maximal-rectangle/description/
- 87. Scramble String
https://leetcode.com/problems/scramble-string/description/"""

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