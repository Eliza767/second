import tabula

my_file = "multiplie.pdf"
my_table = tabula.read_pdf(my_file, pages = 2, multiple_tables = True)

print(my_table[0])
print(my_table[1])