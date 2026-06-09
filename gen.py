import os

script_path = os.path.abspath(__file__)
script_directory = os.path.dirname(script_path)

# Get all files in a directory
def get_files(directory):
  return [file for file in os.listdir(directory) if os.path.isfile(os.path.join(directory, file))]

# Get all sub-directories in a directory
def get_sub_directories(directory):
  return [sub_directory for sub_directory in os.listdir(directory) if os.path.isdir(os.path.join(directory, sub_directory))]

code = ""

for directory in get_sub_directories(script_directory):
  if "Homework" in directory:
    for file in get_files(os.path.join(script_directory, directory)):
      if file.endswith(".py") and file != "gen.py":
        with open(os.path.join(script_directory, directory, file), "r") as f:
          content = f.read()
          code += content + "\n\n"

with open(os.path.join(script_directory, "all_codes.py"), "w") as f:
  f.write(code)