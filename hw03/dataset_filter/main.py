import shutil
from pathlib import Path

def check_unicode(word: str):
  word_id = "U+" + hex(ord(word)).upper().replace("0X", "").rjust(4, "0")
  source = f"final_dataset/{word_id}.png"

  if Path(source).exists():
    return source
  
  word_id = "U+" + hex(ord(word)).upper().replace("0X", "")
  source = f"final_dataset/{word_id}.png"

  if Path(source).exists():
    return source

  return None

def main():
  context: str

  missing_context: set[str] = set()

  with open("1_MOE4808_newline.txt", "r", encoding="utf-8") as file:
    context = file.readlines()

  for s in context:
    s = s.split("\n")[0]
    if len(s) != 1:
      raise Exception("Length of the string is not one")

    word_id = "U+" + hex(ord(s)).upper().replace("0X", "").rjust(4, "0")

    source = check_unicode(s)
    destination = f"moe/{word_id}.png"

    if not source:

      print(f"\r{word_id} not found", end="")
      missing_context.add(s)
      continue

    shutil.copy2(source, destination)

  print(f"Missing {len(missing_context)} words, which write into missing.txt")

  with open("missing.txt", "r", encoding="utf-8") as file:
    seen = "".join(file.readlines())

  with open("missing.txt", "+a", encoding="utf-8") as file:
    for w in missing_context:
      if w in seen: continue
      file.write(f"{w}\n")

  return

if __name__ == "__main__":
  main()