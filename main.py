import os
line = "I cremated your sourdough because you named the starter Gerald, feed him before me, and call me 'the college toaster' - consider it a family intervention."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(line + "\n")
