import tkinter
from tkinter import PhotoImage, filedialog, StringVar
from PIL import Image, ImageFont, ImageDraw
import matplotlib.pyplot as plt

window = tkinter.Tk()
window.title("Watermark App")
window.config(pady=50, padx=50)
image_file = ""
watermark_text =""
def import_image():
    global image_file
    file_path = filedialog.askopenfilename(title="Select a file", filetypes=[("JPEG (*.jpg)", "*.jpg"),("PNG (*.png)", "*.png"),("All files", "*.*")])
    if file_path:
        image_file = file_path
        text_photo.insert(tkinter.END, file_path)
def import_watermark():
    global watermark_text
    watermark_text = logo_var.get()
    return watermark_text
def add_watermark():
    watermark_text = import_watermark()
    image = Image.open(image_file)
    watermark_image = image.copy()
    draw = ImageDraw.Draw(watermark_image)
    w, h = image.size
    x, y = int(w / 2), int(h / 2)
    if x > y:
        font_size = y
    elif y > x:
        font_size = x
    else:
        font_size = x
    font = ImageFont.truetype("arial.ttf", int(font_size / 6))
    draw.text((x,y), text=watermark_text, fill=(0,0,0), font=font, anchor='ms')
    plt.subplot(1,2,1)
    plt.title("Watermark Image")
    watermark_image.show()
    plt.imshow(watermark_image)

canvas = tkinter.Canvas(window, width=300, height=200, bg="blue", highlightthickness=0)
logo = PhotoImage(file="logo.png")
my_image = canvas.create_image(100,100,image=logo)
canvas.grid(column=1, row=0, columnspan=3)
label_file = tkinter.Label(text="Select file you want to watermark:")
label_file.grid(column=1, row=1, pady=10)
text_photo = tkinter.Text(window, height=1, width=30)
text_photo.grid(column=1, row=2)
import_button = tkinter.Button(window, text="Import Image", padx=5, command=import_image)
import_button.grid(column=2, row=2)
label_watermark = tkinter.Label(text="Write your watermark text:")
label_watermark.grid(column=1, row=3)
logo_var = StringVar()
text_logo = tkinter.Entry(window, textvariable=logo_var, width=30)
text_logo.grid(column=0, row=4, columnspan=2, pady=10)
watermark_button = tkinter.Button(window, text="Add Watermark", command=add_watermark)
watermark_button.grid(column=1, row=5)

window.mainloop()
