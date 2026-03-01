import cv2
from ultralytics import YOLO

print("YOLO Modeli Yukleniyor...")
model = YOLO('yolov8m.pt') 

img_path = "OtoParkResim.jpg"
img = cv2.imread(img_path)

if img is None:
    print("HATA:Resim bulunamadi.")
    exit()

print("Resim analiz ediliyor, lütfen bekleyiniz...")

#2: araba, 3: motosiklet, 5: otobus, 7: kamyon ...
vehicle_classes = [2, 3, 5, 7, 39, 67]

# YOLO ile tahmin yap
results = model(img, conf=0.035, classes=vehicle_classes)

# Tespit edilen araclari saklayan liste
detections = results[0].boxes.data.tolist()

car_count = 0
for data in detections:
    # x1, y1, x2, y2 -> kutu koordinatlari
    # conf -> guven skoru
    # cls -> sinif numarasi (araba,otobus vs.)
    x1, y1, x2, y2, conf, cls = data
    x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
    
    # Tespit edilen kutuyu ciz
    cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
    
    car_count += 1

# Ekrana sonucu yaz
font = cv2.FONT_HERSHEY_SIMPLEX
cv2.rectangle(img, (0, 0), (600, 60), (0, 0, 0), -1) 
cv2.putText(img, f'Tespit Edilen Arac Sayisi: {car_count}', (10, 40), font, 0.8, (0, 255, 255), 2, cv2.LINE_AA)

print("--- İŞLEM TAMAMLANDI ---")
print(f"{car_count} adet arac tespit edildi.")
print("Resmi kapatmak için açılan pencere üzerindeyken herhangi bir tuşa basınız.")

# Resmi Ekranda Goster
# Pencereyi buyutulebilir yapiyoruz
cv2.namedWindow("Otopark Analizi", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Otopark Analizi", 1024, 768)
cv2.imshow("Otopark Analizi", img)

# Sonucu bilgisayara kaydet
cv2.imwrite("yolo_analiz_sonucu.jpg", img)

# Herhangi bir tusa basilana kadar bekle
cv2.waitKey(0)
cv2.destroyAllWindows()