from PIL import Image
from openpyxl.styles import PatternFill
import openpyxl

img = Image.open(r"image1.jpg")
print(img.size)

def rgb_to_excel_hex(r, g, b):
    return f"FF{r:02X}{g:02X}{b:02X}"

def Color_determination(x, y):
    list_getpixel = []
    dict_getpixel = {"R":0, "G": 0, "B":0}
    for i in range(10):
        for j in range(10):
            list_getpixel = img.getpixel((x+i, y+j))
            dict_getpixel["R"] += list_getpixel[0]
            dict_getpixel["G"] += list_getpixel[1]
            dict_getpixel["B"] += list_getpixel[2]
    dict_getpixel["R"] //= 100
    dict_getpixel["G"] //= 100
    dict_getpixel["B"] //= 100
    return dict_getpixel

def quantize(c, step=8):
    return (c // step) * step


new_wb = openpyxl.Workbook()
ws = new_wb.active
row = 1

for y in range(0, img.height-10, 10):
    col = 1
    for x in range(0, img.width-10, 10):
        dict_getpixel = Color_determination(x, y)
        dict_getpixel["R"] = quantize(dict_getpixel["R"])
        dict_getpixel["G"] = quantize(dict_getpixel["G"])
        dict_getpixel["B"] = quantize(dict_getpixel["B"])
        excel_color = rgb_to_excel_hex(dict_getpixel["R"], dict_getpixel["G"], dict_getpixel["B"])
        this_cell = ws.cell(row=row, column=col)
        this_cell.fill = PatternFill(
            start_color=excel_color,
            end_color=excel_color,
            fill_type="solid"
        )
        col += 1
    row += 1

new_wb.save("Converter.xlsx")