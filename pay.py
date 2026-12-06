import cv2
from pyzbar.pyzbar import decode

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    for barcode in decode(frame):
        data = barcode.data.decode('utf-8')
        print("Topildi:", data)
        cap.release()
        cv2.destroyAllWindows()
        exit()

    cv2.imshow("QR Scanner", frame)
    if cv2.waitKey(1) == 27:
        break
