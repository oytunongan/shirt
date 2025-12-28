import sys, os
from PIL import Image, ImageOps

if len(sys.argv) < 3:
    sys.exit("Too few coomand-line arguments")
elif len(sys.argv) > 3:
    sys.exit("Too many coomand-line arguments")
elif len(sys.argv) == 3 and sys.argv[1].endswith((".jpg", ".jpeg", ".png")) and sys.argv[
     2].endswith((".jpg", ".jpeg", ".png")) and os.path.splitext(sys.argv[1])[1] == os.path.splitext(sys.argv[2])[1]:
        try:
            shirt = Image.open("shirt.png")
            input = Image.open(sys.argv[1])
            output = input.copy()
            output = ImageOps.fit(output, shirt.size)
            output.paste(shirt, shirt)
            output.save(sys.argv[2])
        except FileNotFoundError:
            sys.exit(1)
elif len(sys.argv) == 3 and sys.argv[1].endswith((".jpg", ".jpeg", ".png")) and sys.argv[
     2].endswith((".jpg", ".jpeg", ".png")) and os.path.splitext(sys.argv[1])[1] != os.path.splitext(sys.argv[2])[1]:
    sys.exit("Input and output have different extensions")
else:
    sys.exit("Invalid input")
