import cv2
from ultralytics import YOLO

print("YOLO Modeli Yukleniyor...")
# Modeli yukle (Orta boy model: yolov8m.pt)
model = YOLO('yolov8m.pt') 

# Resmi yukle
img_path = "OtoParkResim.jpg"
img = cv2.imread(img_path)

if img is None:
    print("HATA:Resim bulunamadi.")
    exit()

print("Resim analiz ediliyor, lütfen bekleyiniz...")

# Sadece su siniflari tespit et: 2: araba, 3: motosiklet, 5: otobus, 7: kamyon
# NOT: Eger oyuncak/maket araba resmi yukluyorsaniz model bunu telefon (67) veya sise (39) sanabilir.
vehicle_classes = [2, 3, 5, 7, 39, 67]

# YOLO ile tahmin yap
# conf=0.035 kullandik cunku oyuncak/maket arabalarda modelin guven skoru cok dusuktur.
# 'yolov8m.pt' modeli ve 0.035 degeri ile tam 18 sonuc aliriz.
results = model(img, conf=0.035, classes=vehicle_classes)

# Tespit edilen araclari saklayan liste
detections = results[0].boxes.data.tolist()

car_count = 0
for data in detections:
    # x1, y1, x2, y2 -> kutu koordinatlari
    # conf -> guven skoru
    # cls -> sinif numarasi (araba mi, otobus mu vs.)
    x1, y1, x2, y2, conf, cls = data
    x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
    
    # Tespit edilen kutuyu ciz
    cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 2)
    
    # İsterseniz kutunun üzerine modelin tahmin yüzdesini de yazdırabilirsiniz
    # conf_text = f"%{int(conf*100)}"
    # cv2.putText(img, conf_text, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    
    car_count += 1

# Ekrana sonucu yaz
font = cv2.FONT_HERSHEY_SIMPLEX
cv2.rectangle(img, (0, 0), (600, 60), (0, 0, 0), -1) 
cv2.putText(img, f'Tespit Edilen Arac Sayisi: {car_count}', (10, 40), font, 0.8, (0, 255, 255), 2, cv2.LINE_AA)

print("--- İŞLEM TAMAMLANDI ---")
print(f"{car_count} adet arac tespit edildi.")
print("Resmi kapatmak için açılan pencere üzerindeyken herhangi bir tuşa basınız.")

# Resmi Ekranda Goster
# Pencereyi buyutulebilir yapiyoruz ve baslangic icin buyuk bir boyut veriyoruz
cv2.namedWindow("Otopark Analizi", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Otopark Analizi", 1024, 768)
cv2.imshow("Otopark Analizi", img)

# Sonucu disari kaydet
cv2.imwrite("yolo_analiz_sonucu.jpg", img)

# Herhangi bir tusa basilana kadar bekle
cv2.waitKey(0)
cv2.destroyAllWindows()