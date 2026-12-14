# Gera o QR Code para o cartão da prenda.
# Uso: pip install "qrcode[pil]"  &&  python generate_qr.py https://o-teu-dominio.up.railway.app
import sys
import qrcode

url = sys.argv[1] if len(sys.argv) > 1 else input("URL da app: ").strip()
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=16, border=4)
qr.add_data(url)
qr.make(fit=True)
qr.make_image(fill_color="#0f4c5c", back_color="white").save("Beyond_Lisbon_J5_QR.png")
print("QR guardado em Beyond_Lisbon_J5_QR.png")
