# ABB IRB 120 Robot Kolu · ROS 2 + Gazebo

6 eksenli ABB IRB 120 endüstriyel robot kolunun ROS 2 Humble ile modellenmesi, Gazebo'da simüle edilmesi ve Python ile yazılmış bir hareket döngüsüyle sürülmesi. ROS 2 öğrenme sürecimin ilk projesi.

---

## Projenin amacı

- Robot kolunun URDF modelini oluşturmak
- Modeli Gazebo'da simüle etmek ve RViz2'de görselleştirmek
- Eklemlere komut gönderen bir ROS 2 düğümü (node) yazmak
- Basit bir al-bırak (pick & place) hareket senaryosunu otomatik çalıştırmak

---

## Klasör yapısı

```
abb-irb120-robot-kolu-ros2/
├─ urdf/
│  └─ abb_irb120.urdf          (6 eksenli robot modeli)
├─ abb_irb120_moveit/
│  ├─ launch/
│  │  └─ gazebo.launch.py      (Gazebo + RViz2'yi başlatır)
│  ├─ abb_irb120_moveit/
│  │  └─ robot_controller.py   (hareket kontrol düğümü)
│  ├─ package.xml
│  └─ setup.py
├─ LEARNING_GUIDE.md           (ayrıntılı öğrenme notları)
└─ README.md                   (bu dosya)
```

---

## Hızlı başlangıç

### Gereksinimler

```bash
# ROS 2 Humble
source /opt/ros/humble/setup.bash

# Gazebo + RViz2
sudo apt install -y ros-humble-gazebo-ros ros-humble-rviz2

# Joint State Publisher
sudo apt install -y ros-humble-joint-state-publisher-gui
```

### 1. Derleme

```bash
git clone https://github.com/F-AKPINAR/abb-irb120-robot-kolu-ros2.git ~/abb-irb120-robot-kolu-ros2
cd ~/abb-irb120-robot-kolu-ros2
colcon build --packages-select abb_irb120_moveit
source install/setup.bash
```

### 2. Terminal 1: simülasyon ortamı

```bash
source /opt/ros/humble/setup.bash
source ~/abb-irb120-robot-kolu-ros2/install/setup.bash

ros2 launch abb_irb120_moveit gazebo.launch.py
```

Açılması gerekenler:
- Gazebo penceresi (3B simülasyon)
- RViz2 (görselleştirme)
- Eklem kaydırıcıları (elle kontrol)

### 3. Terminal 2: hareket kontrolcüsü

```bash
source /opt/ros/humble/setup.bash
source ~/abb-irb120-robot-kolu-ros2/install/setup.bash

ros2 run abb_irb120_moveit robot_controller
```

Beklenen çıktı:

```
[INFO] ABB IRB 120 Robot Controller Started ✓
[INFO] Motion: HOME POSITION
[INFO] Motion: REACH FORWARD
[INFO] Motion: REACH DOWN
[INFO] Motion: GRASP
[INFO] Motion: LIFT
[INFO] Motion: RETURN HOME
```

---

## Öğrenme çıktıları

| Konu | Seviye |
|------|--------|
| Robot modelleme (URDF) | Başlangıç → Orta |
| ROS 2 temelleri | Başlangıç |
| Gazebo simülasyonu | Başlangıç |
| Kinematik | Orta |
| Hareket planlama (kavramsal) | Başlangıç |
| Python + ROS 2 | Orta |

Ayrıntılar için: **[LEARNING_GUIDE.md](LEARNING_GUIDE.md)** (teknik ayrıntılar, DH parametreleri, kinematik, kod yapısı, sonraki adımlar).

---

## Teknik ayrıntılar

### Robot özellikleri

| Parametre | Değer |
|-----------|-------|
| Serbestlik derecesi | 6 (6 döner eklem) |
| Erişim | 0,58 m (üretici değeri) |
| Taşıma kapasitesi | 3 kg (üretici değeri) |
| Eklem tipi | Döner (revolute) |
| Taban | Sabit |

### Modeldeki eklem sınırları

URDF'de kullanılan, basitleştirilmiş sınırlar:

```
Eklem 1: ±180° (Z ekseni etrafında dönme)
Eklem 2: ±90°  (omuz)
Eklem 3: ±120° (dirsek)
Eklem 4: ±180° (bilek dönmesi)
Eklem 5: ±110° (bilek eğimi)
Eklem 6: ±180° (uç işlevci dönmesi)
```

---

## Demo hareketi

Otomatik al-bırak senaryosu:

```
1. HOME POSITION (0 s)   → başlangıç konumu
2. REACH FORWARD (2 s)   → ileri uzanma
3. REACH DOWN    (4 s)   → aşağı inme
4. GRASP         (6 s)   → tutucuyu kapatma
5. LIFT          (8 s)   → nesneyi kaldırma
6. RETURN HOME   (10 s)  → başlangıca dönme
↻ Tekrar (12 s)
```

---

## Sorun giderme

**"gazebo not found"**
```bash
sudo apt install -y gazebo ros-humble-gazebo-ros
```

**"URDF parsing error"**
```bash
# URDF dosyasını doğrula
check_urdf ~/abb-irb120-robot-kolu-ros2/urdf/abb_irb120.urdf
```

**"ROS 2 node not found"**
```bash
source ~/abb-irb120-robot-kolu-ros2/install/setup.bash
```

---

## Sonraki adımlar

- **MoveIt 2 entegrasyonu:** ters kinematik, hareket planlama, çarpışma denetimi
- **Tutucu (gripper) kontrolü:** tutucu modeli, kuvvet geri beslemesi, kavrama simülasyonu
- **Gerçek donanım:** ABB kontrolcüsüyle haberleşme, RAPID programlama
- **İHA kenetlenme sistemi:** görüntü işleme ile İHA algılama, otomatik yakalama ve şarj

---

## Yazar

**Ömer Faruk Akpınar** · Gaziantep Üniversitesi, Uçak Mühendisliği
TEKNOFEST İleri Otonom Sistemler kapsamında İKA + robot kolu çalışması · Aralık 2026

## Kaynaklar

- [ROS 2 Dokümantasyonu](https://docs.ros.org/)
- [Gazebo](https://gazebosim.org/)
- [URDF Eğitimi](http://wiki.ros.org/urdf/Tutorials)
- [MoveIt 2](https://moveit.ros.org/)

## Lisans

MIT Lisansı · eğitim amaçlı kullanılabilir.
