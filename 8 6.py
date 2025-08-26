import tabula

my_file = "table3.pdf"
tabula.convert_into(my_file, "marksheet3.csv")

print("The pdf file has been converted successfully")