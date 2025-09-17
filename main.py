import qrcode
from PIL import Image
import os

def generate_qr():
    url = input("Enter the website URL to generate QR code: ").strip()
    if not url:
        print("URL cannot be empty. Please run the program again.")
        return

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    img = qr.make_image(fill='black', back_color='white').convert('RGB')

    dpi = 300
    size_cm = 5
    size_px = int((size_cm / 2.54) * dpi)

    # Use the updated resampling filter for Pillow
    img = img.resize((size_px, size_px), Image.Resampling.LANCZOS)

    save_path = os.path.join(os.getcwd(), "qrcode.png")
    img.save(save_path, dpi=(dpi, dpi))

    print(f"QR code successfully saved at: {save_path}")

if __name__ == "__main__":
    print("Program started. Please enter the website URL when prompted.")
    generate_qr()
