# Otopark Araç Tespit Sistemi (YOLOv8)

Bu proje, otopark alanlarındaki araçları otomatik olarak tespit edip saymak için **YOLOv8** derin öğrenme modelini ve **OpenCV** kütüphanesini kullanan bir Python otomasyon uygulamasıdır. 
## 🚀 Özellikler
* **Tam Otomatik Sayım:** Kullanıcının hiçbir alana tıklamasına gerek kalmadan resimdeki araçların sayısını bulur.
* **YOLOv8 Yapay Zeka Desteği:** Yüksek doğruluk oranı için `yolov8m.pt` (Medium) modeli kullanılmaktadır.
* **Görselleştirme:** Tespit edilen her araç resim üzerinde yeşil kare içine alınır ve toplam araç sayısı ekrana yazdırılır.
* **Otomatik Model İndirme:** Projeyi çalıştırdığınızda çalışması için gereken model dosyalarını (eğer yoksa) sistem otomatik olarak indirir.
---

## 🛠 Kurulum ve Gereksinimler

Programın çalışabilmesi için bilgisayarınızda **Python** kurulu olması ve aşağıdaki kütüphanelerin indirilmiş olması gerekmektedir. 

Terminalinizi veya Komut İstemcisini (CMD) açarak aşağıdaki komutu çalıştırın:
```bash
pip install opencv-python ultralytics
```

---

## 💻 Kullanım

1. `otopark_detection.py` dosyasının ve tespit edilecek `OtoParkResim.jpg` (Eğer resmi değiştirecekseniz dosya adını kod içerisinden de değiştirmelisiniz) dosyasının aynı klasörde olduğundan emin olun.
2. Terminal üzerinden proje klasörünüzdeyken aşağıdaki komutu çalıştırın:
   ```bash
   python otopark_detection.py
   ```
3. Uygulama çalıştıktan saniyeler sonra analizi tamamlayacak ve size tespit edilen araçları görselleştirerek ekranda gösterecektir. Görüntüyü kapatmak için ekrandayken herhangi bir tuşa basmanız yeterlidir.

---

## 📸 Genel Çıktılar
- Uygulama çalıştıktan sonra masaüstünüze (`yolo_analiz_sonucu.jpg`) analiz yapılmış bir resim kaydedecektir. Ayrıca terminal panelinizden de eş zamanlı olarak başarı süreçlerini takip edebilirsiniz.
