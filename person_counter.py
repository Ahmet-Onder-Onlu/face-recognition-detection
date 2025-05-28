from ultralytics import YOLO
import cv2
import threading
import tkinter as tk
from tkinter import Label, Button, ttk, messagebox
from PIL import Image, ImageTk
import time

class PersonCounterApp:
    def __init__(self, window):
        self.window = window
        self.window.configure(bg='#f0f0f0')
        
        # Model ve kamera değişkenleri
        self.model = None
        self.cap = None
        self.running = False
        
        # Performance tracking
        self.fps_counter = 0
        self.fps_start_time = time.time()
        self.current_fps = 0
        
        # GUI elementleri
        self.label = None
        self.count_label = None
        self.fps_label = None
        self.status_label = None
        self.start_button = None
        self.stop_button = None
        
        # GUI'yi oluştur
        self.create_gui()
        
        # Modeli yükle
        self.load_model()

    def create_gui(self):
        """Kişi sayma arayüzünü oluştur"""
        # Ana başlık
        title_frame = ttk.Frame(self.window)
        title_frame.pack(pady=25)  # Padding'i artırdık
        
        title_label = tk.Label(
            title_frame, 
            text="👥 YOLOv8n Kişi Sayımı",
            font=("Arial", 28, "bold"),  # Font boyutunu büyüttük
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        title_label.pack()
        
        # Ana içerik için frame
        content_frame = ttk.Frame(self.window)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=20)
        
        # Sol panel - kontroller ve bilgiler
        left_panel = ttk.Frame(content_frame, width=350)  # Genişliği artırdık
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 30))
        left_panel.pack_propagate(False)
        
        # Bilgi paneli
        info_frame = ttk.LabelFrame(left_panel, text="Anlık Bilgiler", padding="15")  # Padding artırdık
        info_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Kişi sayısı
        self.count_label = Label(
            info_frame, 
            text="Kişi Sayısı: 0", 
            font=("Arial", 22, "bold"),  # Font boyutunu büyüttük
            bg='#f0f0f0',
            fg='#e74c3c'
        )
        self.count_label.pack(pady=10)

        # FPS bilgisi
        self.fps_label = Label(
            info_frame, 
            text="FPS: 0", 
            font=("Arial", 16),  # Font boyutunu büyüttük
            bg='#f0f0f0',
            fg='#3498db'
        )
        self.fps_label.pack(pady=5)

        # Durum bilgisi
        self.status_label = Label(
            info_frame, 
            text="Model yükleniyor...", 
            font=("Arial", 14),  # Font boyutunu büyüttük
            bg='#f0f0f0',
            fg='#f39c12'
        )
        self.status_label.pack(pady=10)

        # Kontrol butonları
        button_frame = ttk.LabelFrame(left_panel, text="Kamera Kontrolleri", padding="15")
        button_frame.pack(fill=tk.X, pady=(0, 20))

        self.start_button = Button(
            button_frame, 
            text="🎥 Kamerayı Başlat", 
            command=self.start_camera,
            font=("Arial", 16, "bold"),  # Font boyutunu büyüttük
            bg='#27ae60',
            fg='white',
            activebackground='#229954',
            activeforeground='white',
            padx=25,  # Padding artırdık
            pady=15,  # Padding artırdık
            relief='raised',
            bd=3,
            width=20  # Genişlik ekledi
        )
        self.start_button.pack(pady=10, fill=tk.X)

        self.stop_button = Button(
            button_frame, 
            text="⏹️ Kamerayı Durdur", 
            command=self.stop_camera,
            font=("Arial", 16, "bold"),  # Font boyutunu büyüttük
            bg='#e74c3c',
            fg='white',
            activebackground='#c0392b',
            activeforeground='white',
            padx=25,  # Padding artırdık
            pady=15,  # Padding artırdık
            relief='raised',
            bd=3,
            width=20,  # Genişlik ekledi
            state='disabled'
        )
        self.stop_button.pack(pady=10, fill=tk.X)
        
        # Ayarlar frame
        settings_frame = ttk.LabelFrame(left_panel, text="Ayarlar", padding="15")
        settings_frame.pack(fill=tk.X)
        
        # Güven eşiği
        conf_label = ttk.Label(settings_frame, text="Güven Eşiği:", font=("Arial", 12))
        conf_label.pack(anchor='w', pady=(0, 5))
        
        self.conf_var = tk.DoubleVar(value=0.3)
        conf_scale = ttk.Scale(
            settings_frame, 
            from_=0.1, 
            to=0.9, 
            variable=self.conf_var,
            orient='horizontal',
            length=250  # Uzunluğu artırdık
        )
        conf_scale.pack(fill=tk.X, pady=5)
        
        self.conf_value_label = ttk.Label(settings_frame, text="0.30", font=("Arial", 12, "bold"))
        self.conf_value_label.pack(pady=(5, 0))
        
        # Güven eşiği güncellemesi
        def update_conf_label(*args):
            self.conf_value_label.config(text=f"{self.conf_var.get():.2f}")
        
        self.conf_var.trace('w', update_conf_label)
        
        # Sağ panel - Video görüntüsü
        right_panel = ttk.Frame(content_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Video görüntü alanı
        video_frame = ttk.LabelFrame(right_panel, text="Kamera Görüntüsü", padding="15")
        video_frame.pack(fill=tk.BOTH, expand=True)
        
        self.label = Label(
            video_frame, 
            text="Kamera görüntüsü burada görünecek\n\n🎥 Kamerayı başlatmak için sol paneldeki butona tıklayın",
            width=90,  # Genişliği çok artırdık
            height=35,  # Yüksekliği çok artırdık
            bg='black',
            fg='white',
            font=("Arial", 14),  # Font boyutunu büyüttük
            justify='center'
        )
        self.label.pack(padx=15, pady=15, fill=tk.BOTH, expand=True)

    def load_model(self):
        """YOLO modelini yükle"""
        try:
            self.status_label.config(text="YOLO modeli yükleniyor...", fg='#f39c12')
            self.window.update()
            
            # YOLOv8n modelini yükle
            self.model = YOLO('yolov8n.pt')
            
            self.status_label.config(text="✅ Model başarıyla yüklendi", fg='#27ae60')
            print("✅ YOLOv8n modeli başarıyla yüklendi")
            
        except Exception as e:
            error_msg = f"Model yükleme hatası: {str(e)}"
            self.status_label.config(text=f"❌ {error_msg}", fg='#e74c3c')
            messagebox.showerror("Model Hatası", error_msg)

    def start_camera(self):
        """Kamerayı başlat"""
        if not self.running and self.model:
            try:
                self.cap = cv2.VideoCapture(0)
                if not self.cap.isOpened():
                    raise Exception("Kamera açılamadı")
                
                # Kamera ayarları - daha yüksek çözünürlük
                self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)  # Genişliği artırdık
                self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)  # Yüksekliği artırdık
                self.cap.set(cv2.CAP_PROP_FPS, 30)
                self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
                
                self.running = True
                self.start_button.config(state='disabled')
                self.stop_button.config(state='normal')
                self.status_label.config(text="🎥 Kamera çalışıyor", fg='#3498db')
                
                # Video işleme thread'ini başlat
                self.video_thread = threading.Thread(target=self.process_camera, daemon=True)
                self.video_thread.start()
                
                print("🎥 Kamera başlatıldı")
                
            except Exception as e:
                error_msg = f"Kamera başlatma hatası: {str(e)}"
                self.status_label.config(text=f"❌ {error_msg}", fg='#e74c3c')
                messagebox.showerror("Kamera Hatası", error_msg)

    def process_camera(self):
        """Kamera görüntülerini işle"""
        while self.running and self.cap:
            try:
                ret, frame = self.cap.read()
                if not ret:
                    break

                # FPS hesapla
                self.fps_counter += 1
                current_time = time.time()
                if current_time - self.fps_start_time >= 1.0:
                    self.current_fps = self.fps_counter
                    self.fps_counter = 0
                    self.fps_start_time = current_time
                    
                    # FPS'i GUI'de güncelle
                    self.window.after(0, lambda: self.fps_label.config(text=f"FPS: {self.current_fps}"))

                # YOLO ile tahmin yap
                confidence = self.conf_var.get()
                results = self.model.predict(
                    source=frame, 
                    conf=confidence, 
                    save=False, 
                    verbose=False,
                    classes=[0]  # Sadece person class (0)
                )

                # Kişi sayısını hesapla ve çiz
                person_count = 0
                for result in results:
                    for box in result.boxes:
                        cls = int(box.cls[0])
                        if cls == 0:  # Person class
                            person_count += 1
                            
                            # Bounding box koordinatları
                            x1, y1, x2, y2 = map(int, box.xyxy[0])
                            confidence_score = float(box.conf[0])
                            
                            # Dikdörtgen çiz - daha kalın çizgi
                            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 3)
                            
                            # Güven skoru etiketi - daha büyük font
                            label = f"Person {confidence_score:.2f}"
                            label_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.8, 2)[0]  # Font boyutunu artırdık
                            
                            # Etiket arka planı
                            cv2.rectangle(frame, (x1, y1-label_size[1]-15), 
                                        (x1+label_size[0]+10, y1), (0, 255, 0), -1)
                            
                            # Etiket metni
                            cv2.putText(frame, label, (x1+5, y1-8), 
                                      cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 0), 2)

                # Toplam kişi sayısını çiz - daha büyük font
                total_text = f"Toplam Kisi: {person_count}"
                cv2.putText(frame, total_text, (15, 45), 
                          cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)  # Font ve kalınlığı artırdık

                # Frame'i RGB'ye çevir
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                img = Image.fromarray(frame)
                
                # Boyutu daha büyük olarak ayarla
                img = img.resize((960, 540), Image.Resampling.LANCZOS)  # Boyutu büyüttük
                imgtk = ImageTk.PhotoImage(image=img)

                # GUI'yi güncelle
                self.window.after(0, lambda: self.update_gui(imgtk, person_count))

            except Exception as e:
                print(f"Frame işleme hatası: {str(e)}")
                break

    def update_gui(self, imgtk, person_count):
        """GUI elementlerini güncelle"""
        if self.running:
            # Görüntüyü güncelle
            self.label.imgtk = imgtk
            self.label.configure(image=imgtk, text="")
            
            # Kişi sayısını güncelle
            self.count_label.config(text=f"Kişi Sayısı: {person_count}")

    def stop_camera(self):
        """Kamerayı durdur"""
        self.running = False
        
        if self.cap is not None:
            self.cap.release()
            self.cap = None
            
        # GUI elementlerini sıfırla
        self.label.config(
            image='', 
            text="Kamera durduruldu\n\n🎥 Tekrar başlatmak için sol paneldeki butona tıklayın"
        )
        self.count_label.config(text="Kişi Sayısı: 0")
        self.fps_label.config(text="FPS: 0")
        self.status_label.config(text="⏹️ Kamera durduruldu", fg='#7f8c8d')
        
        # Buton durumları
        self.start_button.config(state='normal')
        self.stop_button.config(state='disabled')
        
        print("⏹️ Kamera durduruldu")

    def __del__(self):
        """Temizlik işlemleri"""
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()