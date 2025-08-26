import tabula

my_file = "multiplie.pdf"
tabula.convert_into(my_file, "marksheet.csv")

print("The pdf file has been converted successfully")