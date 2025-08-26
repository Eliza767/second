import tabula

my_file = "table3.pdf"
my_table = tabula.read_pdf(my_file, pages = 1, multiple_tables = True)

print(my_table)