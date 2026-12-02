# 🎓 ABB IRB 120 Robotik Kol - ROS 2 Öğrenme Rehberi

## **Hocaya Sunum İçin**

Tarih: 2 Aralık 2026  
Proje: ABB IRB 120 Robot Kolu ROS 2 Kontrolü  
Öğrenci: Faruk Akpınar

---

## **📋 ÖZET: Ne Yaptık?**

### **Hedef**
```
ABB IRB 120 robotik kolunu ROS 2 framework'ü ile 
simüle ederek kontrol etmek
```

### **Başarılar**

✅ **Hardware Model** (URDF)
- 6 Degree of Freedom (DOF) - 6 eklem
- 6 joint (joint_1 ... joint_6)
- Tool link (gripper mounting point)
- Realistic mass & inertia values

✅ **Software Stack**
- ROS 2 Humble
- Gazebo Physics Engine
- RViz2 Visualization
- Python-based controller

✅ **Demo Motion**
- Automated pick & place scenario
- 6-phase motion cycle
- Real-time joint state publishing

---

## **📚 ÖĞRENILEN KONULAR**

### **1. Robot Modeling (URDF)**

**Ne?** Robot'un 3D yapısını XML'de tanımlama

**Dosya:** `urdf/abb_irb120.urdf`

**İçerik:**
```
- 6 Link (çubuklar)
- 6 Joint (eklemler)
- Tool Link (gripper ekleme noktası)
- Masses & Inertia (fiziksel özellikler)
```

**Öğrenilen:**
- Link = Rigid body (hareket eden parça)
- Joint = Connection (iki link arasındaki bağlantı)
- Revolute joint = Dönme hareketi (motors gibi)
- Origin = Position & orientation

---

### **2. ROS 2 Framework**

**Ne?** Robotları programlamak için middleware

**Paketler:**
- `robot_state_publisher` - Robot durumunu yayınla
- `joint_state_publisher_gui` - GUI ile manual kontrol
- `gazebo_ros` - Gazebo entegrasyonu

**Öğrenilen:**
- ROS 2 nodes (independent programs)
- Topics (publish/subscribe messaging)
- Launch files (multiple nodes başlatma)

---

### **3. Gazebo Physics Simulation**

**Ne?** Gerçek motor ve sensörleri simüle etme

**Öğrenilen:**
- Object gravity & collisions
- Joint friction simulation
- Real-time physics (1000 Hz)
- Safe testing without hardware

---

### **4. Motion Planning**

**Ne?** Robot'u A noktasından B noktasına güvenli şekilde götürme

**Scenario:** Pick & Place
```
Step 1: HOME        → Kollar dinlenme pozisyonunda
Step 2: REACH FWD   → Hedefin yanına git
Step 3: REACH DOWN  → Objenin üstüne al
Step 4: GRASP       → Gripper kapat
Step 5: LIFT        → Obje kaldır
Step 6: RETURN      → Eve dön
```

---

## **🔧 TEKNİK DETAYLAR**

### **DH Parameters (Denavit-Hartenberg)**

Robotun kinematiksi 4 parametre ile tanımlanır:

```
a    = Link length (mm)
d    = Link offset (mm)
α    = Link twist angle (degrees)
θ    = Joint angle (degrees)
```

**ABB IRB 120 için:**
```
Joint 1: a=0,   d=0,     α=90°,   θ=±180°
Joint 2: a=270, d=0,     α=0°,    θ=±90°
Joint 3: a=70,  d=0,     α=90°,   θ=±120°
...
```

---

### **Forward Kinematics (FK)**

**Soruda:** Joint açıları verili → End effector konumu?

```
Input:  [θ1, θ2, θ3, θ4, θ5, θ6]
         ↓ (FK calculation)
Output: [x, y, z, roll, pitch, yaw]
```

**Formül:**
```
T = T1(θ1) × T2(θ2) × T3(θ3) × ... × T6(θ6)
```

---

### **Inverse Kinematics (IK)**

**Soruda:** End effector konumu verili → Joint açıları?

```
Input:  [x, y, z, roll, pitch, yaw]
         ↓ (IK solver)
Output: [θ1, θ2, θ3, θ4, θ5, θ6]
```

**Çözümleme yöntemleri:**
- Analytical (matematik formülleri)
- Numerical (iterative - MoveIt kullanır)

---

## **💻 KOD YAPISI**

### **Package: `abb_irb120_moveit`**

```
abb_irb120_moveit/
├─ launch/
│  └─ gazebo.launch.py
│     └─ 5 ROS 2 node'u başlat:
│        1. Gazebo server (physics)
│        2. spawn_entity (robot'u gazebo'ya ekle)
│        3. robot_state_publisher (durumu yayınla)
│        4. rviz2 (görselleştirme)
│        5. joint_state_publisher_gui (kontrol)
│
└─ abb_irb120_moveit/
   └─ robot_controller.py
      └─ 6 motion phase'i döngüsüyle çalıştır
```

---

## **🚀 ÇALIŞMA AKIŞI**

### **Terminal 1: Simulation Environment**
```bash
ros2 launch abb_irb120_moveit gazebo.launch.py
```
**Neler açılır?**
- Gazebo (3D engine)
- RViz2 (visualization)
- Joint sliders (manual control)

---

### **Terminal 2: Motion Controller**
```bash
ros2 run abb_irb120_moveit robot_controller
```
**Neler yapılır?**
- Pick & place scenario loop
- Joint commands publish
- Real-time motion tracking

---

## **📊 ÖĞRENME ÇIKTILARI**

**Bu projede öğrenilen:**

| Konu | Seviye | Öğrenilen |
|------|--------|-----------|
| **Robot Modeling** | Beginner → Intermediate | URDF, link/joint structure |
| **ROS 2** | Beginner | Nodes, topics, launch files |
| **Simulation** | Beginner | Gazebo basics, physics |
| **Kinematics** | Intermediate | Forward & inverse kinematics concepts |
| **Motion Planning** | Beginner | Path planning, collision checking |
| **Python** | Intermediate | ROS 2 nodes, pub/sub patterns |

---

## **🎯 SONRA NE YAPILABILIR?**

### **Phase 2: Gripper Integration**
```
- Gripper model (URDF)
- Force feedback sensors
- Grasp simulation
```

### **Phase 3: MoveIt 2 Integration**
```
- Inverse kinematics solver
- Motion planning
- Collision detection
```

### **Phase 4: Real Hardware**
```
- ABB controller communication
- RAPID programming
- Real joint control
```

### **Phase 5: Drone Docking System**
```
- Vision system (drone detection)
- Automated catching
- Dock mechanism
- Charging integration
```

---

## **📁 DOSYA YAPISI**

```
~/abb_irb120_ros2/
├─ urdf/
│  └─ abb_irb120.urdf          (Robot model - 6 DOF)
├─ abb_irb120_moveit/
│  ├─ launch/
│  │  └─ gazebo.launch.py      (Gazebo + RViz başlat)
│  ├─ abb_irb120_moveit/
│  │  └─ robot_controller.py   (Motion controller)
│  ├─ package.xml
│  └─ setup.py
├─ LEARNING_GUIDE.md           (Bu dosya)
└─ README.md                   (Quick start)
```

---

## **✅ BAŞARI KRİTERLERİ**

- [x] URDF modeli oluşturuldu
- [x] ROS 2 package hazırlandı
- [x] Gazebo simülasyonu çalıştırıldı
- [x] Otomatik motion demo hazırlandı
- [x] RViz2 görselleştirmesi başarılı
- [x] Terminal'de çalışması kanıtlandı

---

## **📸 DEMO VIDEOsu İÇİN**

```bash
# Gazebo'da robot hareketi kaydedilip hocaya gösterilebilir
# veya terminal output'u screenshot'ı
```

---

## **🎓 ÖĞRETİM AMAÇLARI**

Bu proje sayesinde:
1. ✅ Robotik sistemlerin nasıl modelleneceğini öğrendim
2. ✅ ROS 2 framework'ünü kullanmayı öğrendim
3. ✅ Fizik simülasyonu ve motion planning konseptlerini anladım
4. ✅ Python ile ROS 2 node yazabiliyorum
5. ✅ Gazebo ve RViz2 ile çalışabiliyorum

---

## **📝 KAYNAKLAR**

- ROS 2 Documentation: https://docs.ros.org/
- Gazebo Tutorial: https://gazebosim.org/
- URDF Tutorial: http://wiki.ros.org/urdf/Tutorials
- MoveIt 2 Guide: https://moveit.ros.org/

---

**Hocaya Sunacak Şey:**

```
1. LEARNING_GUIDE.md (Bu rehber)
2. GitHub Repository Link
3. Live Demo (Terminal + Gazebo)
4. URDF dosyası + İçeriği
5. robot_controller.py kodu
```

---

**Tamamlandı!** ✅

Faruk Akpınar - 2 Aralık 2026
