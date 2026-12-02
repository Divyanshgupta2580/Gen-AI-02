# How to get all the dictonary in python

import pypdf
import pytesseract
import PIL

print("pypdf version: ", pypdf.__version__)
print("pytesseract version: ", pytesseract.__version__)
print("PIL version: ", PIL.__version__)

print(dir(pypdf))
print(dir(pytesseract))
print(dir(PIL))