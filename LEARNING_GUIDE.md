# ABB IRB 120 Robot Kolu · ROS 2 Öğrenme Rehberi

Tarih: 2 Aralık 2026
Proje: ABB IRB 120 robot kolunun ROS 2 ile kontrolü
Hazırlayan: Ömer Faruk Akpınar

---

## Özet: ne yaptık?

### Hedef

ABB IRB 120 robot kolunu ROS 2 ile simüle ederek kontrol etmek.

### Yapılanlar

**Donanım modeli (URDF)**
- 6 serbestlik derecesi (6 eklem: `joint_1` … `joint_6`)
- Tutucu bağlantı noktası için bir uç bağlantısı (tool link)
- Gerçekçi kütle ve atalet değerleri

**Yazılım altyapısı**
- ROS 2 Humble
- Gazebo fizik motoru
- RViz2 görselleştirme
- Python ile yazılmış kontrol düğümü

**Demo hareketi**
- Otomatik al-bırak senaryosu
- 6 aşamalı hareket döngüsü
- Eklem durumlarının gerçek zamanlı yayınlanması

---

## Öğrenilen konular

### 1. Robot modelleme (URDF)

**Nedir?** Robotun 3B yapısının XML ile tanımlanması.

**Dosya:** `urdf/abb_irb120.urdf`

**İçerik:**
- 6 bağlantı (link)
- 6 eklem (joint)
- Uç bağlantısı (tutucu bağlantı noktası)
- Kütle ve atalet (fiziksel özellikler)

**Öğrendiklerim:**
- Link: rijit cisim (hareket eden parça)
- Joint: iki link arasındaki bağlantı
- Revolute joint: dönme hareketi yapan eklem (motorlu eklemler gibi)
- Origin: konum ve yönelim

---

### 2. ROS 2

**Nedir?** Robot programlamak için kullanılan ara katman yazılımı (middleware).

**Kullanılan paketler:**
- `robot_state_publisher`: robotun durumunu yayınlar
- `joint_state_publisher_gui`: arayüzden elle eklem kontrolü
- `gazebo_ros`: Gazebo entegrasyonu

**Öğrendiklerim:**
- Düğümler (node): bağımsız çalışan programlar
- Konular (topic): yayınla/abone ol (publish/subscribe) mesajlaşması
- Launch dosyaları: birden fazla düğümü birlikte başlatma

---

### 3. Gazebo fizik simülasyonu

**Nedir?** Motorların, sensörlerin ve fiziksel ortamın simülasyonu.

**Öğrendiklerim:**
- Yerçekimi ve çarpışmalar
- Eklem sürtünmesinin simülasyonu
- Gerçek zamanlı fizik (1000 Hz)
- Donanım olmadan güvenli test

---

### 4. Hareket planlama

**Nedir?** Robotu A noktasından B noktasına güvenli şekilde götürmek.

**Senaryo:** al-bırak
```
Adım 1: HOME        → kol başlangıç konumunda
Adım 2: REACH FWD   → hedefin yanına gitme
Adım 3: REACH DOWN  → nesnenin üzerine inme
Adım 4: GRASP       → tutucuyu kapatma
Adım 5: LIFT        → nesneyi kaldırma
Adım 6: RETURN      → başlangıca dönme
```

Bu projede hareketler önceden tanımlı eklem açılarıyla yapılıyor; gerçek bir planlayıcı (MoveIt 2) sonraki adım.

---

## Teknik ayrıntılar

### DH parametreleri (Denavit-Hartenberg)

Robotun kinematiği her eklem için 4 parametreyle tanımlanır:

```
a = bağlantı uzunluğu (mm)
d = bağlantı kaçıklığı (mm)
α = bağlantı burulma açısı (derece)
θ = eklem açısı (derece)
```

**ABB IRB 120 için:**
```
Eklem 1: a=0,   d=0, α=90°, θ=±180°
Eklem 2: a=270, d=0, α=0°,  θ=±90°
Eklem 3: a=70,  d=0, α=90°, θ=±120°
...
```

---

### İleri kinematik (FK)

**Soru:** Eklem açıları biliniyorsa uç işlevcinin konumu nedir?

```
Girdi:  [θ1, θ2, θ3, θ4, θ5, θ6]
         ↓ (FK hesabı)
Çıktı:  [x, y, z, roll, pitch, yaw]
```

**Formül:**
```
T = T1(θ1) × T2(θ2) × T3(θ3) × ... × T6(θ6)
```

---

### Ters kinematik (IK)

**Soru:** Uç işlevcinin konumu biliniyorsa eklem açıları nedir?

```
Girdi:  [x, y, z, roll, pitch, yaw]
         ↓ (IK çözücü)
Çıktı:  [θ1, θ2, θ3, θ4, θ5, θ6]
```

**Çözüm yöntemleri:**
- Analitik (kapalı form matematiksel çözüm)
- Sayısal (yinelemeli; MoveIt bu yöntemi kullanır)

---

## Kod yapısı

### Paket: `abb_irb120_moveit`

```
abb_irb120_moveit/
├─ launch/
│  └─ gazebo.launch.py
│     └─ 5 ROS 2 düğümünü başlatır:
│        1. Gazebo sunucusu (fizik)
│        2. spawn_entity (robotu Gazebo'ya ekler)
│        3. robot_state_publisher (durumu yayınlar)
│        4. rviz2 (görselleştirme)
│        5. joint_state_publisher_gui (elle kontrol)
│
└─ abb_irb120_moveit/
   └─ robot_controller.py
      └─ 6 hareket aşamasını döngü halinde çalıştırır
```

---

## Çalıştırma akışı

### Terminal 1: simülasyon ortamı
```bash
ros2 launch abb_irb120_moveit gazebo.launch.py
```
Açılanlar:
- Gazebo (3B motor)
- RViz2 (görselleştirme)
- Eklem kaydırıcıları (elle kontrol)

### Terminal 2: hareket kontrolcüsü
```bash
ros2 run abb_irb120_moveit robot_controller
```
Yaptıkları:
- Al-bırak senaryosunu döngüde çalıştırır
- Eklem komutlarını yayınlar
- Hareketi gerçek zamanlı izler

---

## Öğrenme çıktıları

| Konu | Seviye | Öğrenilen |
|------|--------|-----------|
| **Robot modelleme** | Başlangıç → Orta | URDF, link/joint yapısı |
| **ROS 2** | Başlangıç | Düğümler, konular, launch dosyaları |
| **Simülasyon** | Başlangıç | Gazebo temelleri, fizik |
| **Kinematik** | Orta | İleri ve ters kinematik kavramları |
| **Hareket planlama** | Başlangıç | Yol planlama ve çarpışma denetimi kavramları |
| **Python** | Orta | ROS 2 düğümleri, yayınla/abone ol yapısı |

---

## Sonraki adımlar

### Tutucu entegrasyonu
- Tutucu modeli (URDF)
- Kuvvet geri besleme sensörleri
- Kavrama simülasyonu

### MoveIt 2 entegrasyonu
- Ters kinematik çözücü
- Hareket planlama
- Çarpışma denetimi

### Gerçek donanım
- ABB kontrolcüsüyle haberleşme
- RAPID programlama
- Gerçek eklem kontrolü

### İHA kenetlenme sistemi
- Görüntü işleme ile İHA algılama
- Otomatik yakalama
- Kenetlenme mekanizması
- Şarj entegrasyonu

---

## Dosya yapısı

```
~/abb-irb120-robot-kolu-ros2/
├─ urdf/
│  └─ abb_irb120.urdf          (robot modeli, 6 eksen)
├─ abb_irb120_moveit/
│  ├─ launch/
│  │  └─ gazebo.launch.py      (Gazebo + RViz2'yi başlatır)
│  ├─ abb_irb120_moveit/
│  │  └─ robot_controller.py   (hareket kontrolcüsü)
│  ├─ package.xml
│  └─ setup.py
├─ LEARNING_GUIDE.md           (bu dosya)
└─ README.md                   (hızlı başlangıç)
```

---

## Tamamlanan adımlar

- [x] URDF modeli oluşturuldu
- [x] ROS 2 paketi hazırlandı
- [x] Gazebo simülasyonu çalıştırıldı
- [x] Otomatik hareket demosu hazırlandı
- [x] RViz2 görselleştirmesi çalıştı
- [x] Terminalde çalıştığı doğrulandı

---

## Bu projeyle kazandıklarım

1. Robotik sistemlerin nasıl modelleneceğini öğrendim.
2. ROS 2 kullanmayı öğrendim.
3. Fizik simülasyonu ve hareket planlama kavramlarını anladım.
4. Python ile ROS 2 düğümü yazabiliyorum.
5. Gazebo ve RViz2 ile çalışabiliyorum.

---

## Sunum için içerik

1. LEARNING_GUIDE.md (bu rehber)
2. GitHub deposu bağlantısı
3. Canlı demo (terminal + Gazebo); robotun hareketi ekran kaydıyla da gösterilebilir
4. URDF dosyası ve içeriği
5. `robot_controller.py` kodu

---

## Kaynaklar

- ROS 2 Dokümantasyonu: https://docs.ros.org/
- Gazebo: https://gazebosim.org/
- URDF Eğitimi: http://wiki.ros.org/urdf/Tutorials
- MoveIt 2: https://moveit.ros.org/
