import openpyxl

book = openpyxl.load_workbook("/Users/jagdishpatil/Desktop/selenium_practice/practice.xlsx")
sheet = book.active

cell = sheet.cell(row=2 , column= 3)
print ("Cell value :",cell.value)