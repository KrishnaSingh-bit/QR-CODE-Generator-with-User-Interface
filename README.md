# QR Code Generator | with UI | Python (CTK/Tkinter,QRCODE)

A modern **QR Code Generator** built using **Python**, **CustomTkinter**, and **qrcode** libraries.  
This GUI application allows users to generate QR codes for any URL, preview them, and download them as PNG or JPG images.

---

## Features

- Enter a URL and generate a QR code instantly.
- Preview the generated QR code in the app.
- Download the QR code as a PNG or JPG image.
- Clear the input field easily.
- Modern and sleek GUI using CustomTkinter.
- Customizable QR code colors.

---

## Screenshot

![QR Code Generator Screenshot](screenshot.png)  

---

## Installation

1. Clone this repository or download the source code:

```
git clone https://github.com/KrishnaSingh-bit/QR-CODE-Generator-with-User-Interface.git
cd QR-CODE-Generator-with-User-Interface
```

2. Install the required Python libraries:

```
pip install qrcode[pil] customtkinter
```
or, if you want to install them separately:
```
pip install qrcode[pil]
pip install customtkinter
```

3. Usage
Run the application:

```
python qr_code_generator.py
```
---

## Usage

1. Enter the URL you want to generate a QR code for.
2. Click **Generate!** to preview the QR code.
3. Click **Download** to save the QR code image.
4. Use **Clear** to reset the input field.

---

## Customization

- **Background and QR colors:** Modify the `fill_color` and `back_color` in the `Url_Gen()` or `Download_qr()` functions.
- **Window transparency:** Adjust `window.attributes("-alpha", 0.95)` for different opacity.
- **Fonts and styling:** Modify the `font` and `fg_color` parameters in the buttons and labels.

---

## Dependencies

- `Python 3`
- `qrcode`
- `CustomTkinter` / `Tkinter`

---

## Author
### Krishna Singh
**GitHub:** https://github.com/KrishnaSingh-bit

---