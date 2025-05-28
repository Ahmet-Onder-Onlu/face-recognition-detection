# 👥 YOLOv8n Canlı Kişi Sayım Uygulaması (Tkinter GUI ile)

Bu proje, Ultralytics'in YOLOv8n modelini kullanarak canlı kamera akışından gerçek zamanlı kişi tespiti ve sayımı yapan bir Python uygulamasıdır. Kullanıcı dostu bir Tkinter arayüzü ile donatılmıştır ve performansı optimize etmek için çoklu iş parçacığı (threading) kullanır.

## ✨ Özellikler

* **Gerçek Zamanlı Kişi Sayımı:** Canlı kamera akışından anlık olarak kişi tespiti ve sayımı yapar.
* **YOLOv8n Modeli:** Hızlı ve verimli nesne tespiti için önceden eğitilmiş YOLOv8n modelini kullanır.
* **Tkinter GUI:** Kullanıcı dostu ve etkileşimli bir grafik arayüz sunar.
* **Çoklu İş Parçacığı (Threading):** Kamera akışı ve model tahminleri ayrı bir iş parçacığında çalışarak ana arayüzün donmasını engeller.
* **Ayarlanabilir Güven Eşiği:** Kullanıcının tespit doğruluğunu kontrol etmesi için güven eşiği (confidence threshold) ayarı.
* **FPS Gösterimi:** Uygulamanın anlık performansını izlemek için saniyedeki kare sayısı (FPS) göstergesi.
* **Gelişmiş Görselleştirme:** Tespit edilen kişilerin etrafına sınırlayıcı kutular, güven skorları ve genel kişi sayısı etiketi ekler.

## 🚀 Kurulum

Uygulamayı çalıştırmadan önce gerekli kütüphaneleri yüklemeniz gerekmektedir.

1.  **Depoyu Klonlayın (İsteğe Bağlı):**
    ```bash
    git clone [https://github.com/KULLANICI_ADINIZ/proje_adi.git](https://github.com/KULLANICI_ADINIZ/proje_adi.git)
    cd proje_adi
    ```
    (Eğer bir GitHub deposuna yüklüyorsanız bu adımı kullanın. Aksi takdirde, dosyaları projenizin klasörüne taşıyın.)

2.  **Sanal Ortam Oluşturun (Önerilir):**
    ```bash
    python -m venv venv
    # Windows
    .\venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Gerekli Kütüphaneleri Yükleyin:**
    ```bash
    pip install ultralytics opencv-python pillow
    ```
    * `ultralytics`: YOLO modelleri için.
    * `opencv-python`: Kamera işlemleri ve görüntü işleme için.
    * `pillow`: Tkinter'da görüntü göstermek için.

4.  **YOLOv8n Modelini İndirin:**
    Uygulama otomatik olarak `yolov8n.pt` dosyasını indirmeye çalışacaktır. Ancak manuel olarak indirmek isterseniz, [Ultralytics GitHub sayfasından](https://github.com/ultralytics/ultralytics/releases) `yolov8n.pt` dosyasını indirip projenizin ana dizinine yerleştirebilirsiniz.

## 💡 Kullanım

1.  Yukarıdaki kurulum adımlarını tamamladığınızdan emin olun.
2.  Uygulamayı başlatmak için ana Python dosyasını çalıştırın:
    ```bash
    python main.py # veya projenizin ana dosyasının adı
    ```
3.  Uygulama penceresi açıldığında:
    * Sol paneldeki "Kamerayı Başlat" butonuna tıklayarak canlı kamera akışını başlatın.
    * Kamera görüntüsü sağ panelde görünecektir. Tespit edilen kişiler sınırlayıcı kutularla işaretlenecek ve kişi sayısı sol panelde güncellenecektir.
    * Güven eşiği kaydırma çubuğunu kullanarak modelin hassasiyetini ayarlayabilirsiniz.
    * "Kamerayı Durdur" butonu ile akışı istediğiniz zaman durdurabilirsiniz.

## ⚠️ Önemli Notlar

* Uygulamanın düzgün çalışması için bir web kamerasına ihtiyacınız vardır.
* Modelin ilk yüklenmesi biraz zaman alabilir.
* FPS, kullanılan donanıma ve kamera çözünürlüğüne göre değişiklik gösterebilir.

## 📄 Lisans

Bu proje, [GNU Genel Kamu Lisansı v2.0 (GPL-2.0)](LICENSE) altında lisanslanmıştır. Daha fazla bilgi için `LICENSE` dosyasına bakın.

---