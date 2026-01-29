import cv2
from pyzbar.pyzbar import decode

def scan_barcode():
    cap = cv2.VideoCapture(0)
    print("📷 Scanner started. Show barcode...")

    while True:
        ret, frame = cap.read()
        for barcode in decode(frame):
            sku = barcode.data.decode('utf-8')
            print("✅ Scanned SKU:", sku)
            cap.release()
            cv2.destroyAllWindows()
            return sku

        cv2.imshow("Scanner", frame)
        if cv2.waitKey(1) == 27:
            break
