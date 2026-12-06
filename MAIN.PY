import qrcode
from PIL import Image

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=12,
    border=4,
)

qr.add_data("https://chatgpt.com/")
qr.make(fit=True)

qr_img = qr.make_image(fill_color="#0A1AFF", back_color="white").convert("RGB")

logo = Image.open("logo.png")
logo_size = 80
logo = logo.resize((logo_size, logo_size))

pos = (
    (qr_img.size[0] - logo_size) // 2,
    (qr_img.size[1] - logo_size) // 2
)

qr_img.paste(logo, pos)
qr_img.save("design_qr.png")

print("Design QR tayyor!")
