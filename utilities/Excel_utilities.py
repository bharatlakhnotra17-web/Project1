from xlrd import open_workbook

path = "C:\\Users\\bhara\\Desktop\\PY Selenium\\Project1\\test_data\\Data.xlsx"


def login_data():
    wb = open_workbook('C:\\Users\\bhara\\Desktop\\PY Selenium\\Project1\\test_data\\Data.xlsx')
    sheet = wb.sheet_by_name('Sheet1')


    data = []
    for i in range(1,sheet.nrows):
        row= sheet.row_values(i,0,2)
        data.append(row)
    return data



def reg_data():
    wb = open_workbook('C:\\Users\\bhara\\Desktop\\PY Selenium\\Project1\\test_data\\Data.xlsx')
    sheet = wb.sheet_by_name('Sheet2')

    data = []
    for i in range(1, sheet.nrows):
        row = sheet.row_values(i,1 , 7)
        data.append(row)
    return data


def cart_data():
    wb = open_workbook(path)
    sheet = wb.sheet_by_name('Sheet3')

    data = []
    for i in range(1, sheet.nrows):
        row = sheet.row_values(i,0,1)
        data.append(row)
    return data