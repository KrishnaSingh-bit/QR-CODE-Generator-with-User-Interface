import qrcode
from customtkinter import *
from tkinter import Tk
from tkinter.filedialog import asksaveasfilename

window = CTk()
window.geometry("800x380")
window.title("QR Code Generator")
window.configure(fg_color = "#15191B")
window.resizable(False,False)
window.attributes("-alpha", 1)

url = "github.com/KrishnaSingh-bit/" 

def imageU():
    global url
    url = textbox.get("0.0", "end").strip()
    qr = qrcode.QRCode()
    qr.add_data(url)
    qr.make(fit = True)
    return qr

def Url_Gen():
    img = imageU().make_image(fill_color="#000000", back_color="#00CBB8").convert("RGB")
    Ctkimg = CTkImage(img, size=(250, 250))
    qr_label = CTkLabel(ILabel, image=Ctkimg,text = "")
    qr_label.place(relx=0.5, rely=0.5, anchor="center")

def Url_erase():
    textbox.delete("0.0","end")

def Download_qr():
    img = imageU().make_image(fill_color="#000000", back_color="#00CBB8").convert("RGB") # Change colour settings accordingly
    file_path = asksaveasfilename(title="Save Image As",initialfile="QRCode.png", defaultextension=".png", filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")])
    img.save(file_path)

frame = CTkFrame(window, fg_color="#00CBB8", corner_radius=10)

frame_qr = CTkFrame(frame, width=300, height=300,fg_color="#061413", corner_radius=10)

ILabel = CTkFrame(frame_qr, width=220, height=220, corner_radius=10)
ILabel.place(relx=0.5, rely=0.1, anchor="n", y=-10)

frame_qr.grid(row=0, column=1,rowspan=6, sticky="nsew",padx = 10,pady = 20,ipadx=0, ipady=0)

button_qr = CTkButton(frame_qr, text="Download", command=Download_qr, 
                   fg_color="#00CBB8", hover_color="#6a00ff", text_color="#ffffff", 
                   corner_radius=10, font=("Arial", 14, "bold"))
button_qr.place(relx=0.5, rely=1.0, anchor="s", y=-10)

Label = CTkLabel(frame,text= "QRCODE Generator",font=("Century Gothic",30,"bold"),text_color="#ffffff")
Label.grid(row=0, column=0, sticky="nw",pady = 20,padx = 15,ipadx=0, ipady=0)

Label2 = CTkLabel(frame,text= "Enter URL:",font=("Century Gothic",18,"bold"),text_color="#ffffff")
Label2.grid(row=1, column=0, sticky="nw",pady = 0,padx = 15,ipadx=0, ipady=0)

textbox = CTkTextbox(frame, width=380, height=45, 
                     fg_color="#ffffff", text_color="#000000", 
                     corner_radius=10, font=("Century Gothi", 20, "bold"))
textbox.grid(row=2,column=0,sticky="nw",pady = 0,padx = 15,ipadx=0, ipady=0)

buttonG = CTkButton(frame, text="Generate!", command=Url_Gen, 
                   fg_color="#000000", hover_color="#6a00ff", text_color="#ffffff", 
                   corner_radius=10, width=120,height=40, font=("Arial", 14, "bold"))
buttonG.grid(row=3,column=0,sticky="nw",pady = 0,padx = 80,ipadx=0, ipady=0)

buttonC = CTkButton(frame, text="Clear", command=Url_erase, 
                   fg_color="#000000", hover_color="#ff0000", text_color="#ffffff", 
                   corner_radius=10, width=120,height=40, font=("Arial", 14, "bold"))
buttonC.grid(row=3,column=0,sticky="ne",pady = 0,padx = 80,ipadx=0, ipady=0)

Label = CTkLabel(frame,text= "By Krishna",font=("Century Gothic",15,"bold"),text_color="#ffffff")
Label.grid(row=5, column=0, sticky="s",pady = 20,padx = 15,ipadx=0, ipady=0)

frame.pack(fill = "both", expand = True, padx=30,pady=20)


def on_focus_in(event):
    if textbox.get("0.0", "end-1c").strip() == "Enter URL here...":
        textbox.delete("0.0", "end")
        textbox.configure(text_color="#000000")

textbox.insert("0.0", "Enter URL here...")
textbox.configure(text_color="#888888") 
textbox.bind("<FocusIn>", on_focus_in)

Url_Gen()
window.mainloop()