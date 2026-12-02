# ABB IRB 120 Robotik Kol - ROS 2 Kontrolü

**🤖 6-DOF Industrial Robot Arm** | **📚 Öğrenme Projesi** | **🎓 TEKNOFEST**

---

## 🎯 Proje Amacı

ABB IRB 120 robotik kolunu **ROS 2 framework'ü** kullanarak:
- ✅ 3D model (URDF) oluşturmak
- ✅ Gazebo'da simüle etmek
- ✅ Otomatik motion planning yapmak
- ✅ Real-time kontrol sağlamak

---

## 📂 Klasör Yapısı

```
abb_irb120_ros2/
├─ urdf/
│  └─ abb_irb120.urdf          (6-DOF robot model)
├─ abb_irb120_moveit/
│  ├─ launch/
│  │  └─ gazebo.launch.py      (Gazebo + RViz başlat)
│  ├─ abb_irb120_moveit/
│  │  └─ robot_controller.py   (Motion controller)
│  ├─ package.xml
│  └─ setup.py
├─ LEARNING_GUIDE.md           (Detaylı eğitim rehberi)
└─ README.md                   (Bu dosya)
```

---

## 🚀 Hızlı Başlangıç

### **Gereksinimler**
```bash
# ROS 2 Humble
source /opt/ros/humble/setup.bash

# Gazebo + RViz2
sudo apt install -y ros-humble-gazebo-ros ros-humble-rviz2

# Joint State Publisher
sudo apt install -y ros-humble-joint-state-publisher-gui
```

---

### **Adım 1: Build**
```bash
cd ~/abb_irb120_ros2
colcon build --packages-select abb_irb120_moveit
source install/setup.bash
```

---

### **Adım 2: Terminal 1 - Simulation Environment**
```bash
source /opt/ros/humble/setup.bash
source ~/abb_irb120_ros2/install/setup.bash

ros2 launch abb_irb120_moveit gazebo.launch.py
```

**Görülmesi gereken:**
- Gazebo window (3D simulation)
- RViz2 (visualization)
- Joint sliders (manual control)

---

### **Adım 3: Terminal 2 - Motion Controller**
```bash
source /opt/ros/humble/setup.bash
source ~/abb_irb120_ros2/install/setup.bash

ros2 run abb_irb120_moveit robot_controller
```

**Çıktı:**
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

## 🎓 Öğrenme Çıktıları

Bu projeden öğrenilen:

| Konu | Seviye |
|------|--------|
| Robot Modeling (URDF) | Beginner → Intermediate |
| ROS 2 Framework | Beginner |
| Gazebo Simulation | Beginner |
| Kinematics | Intermediate |
| Motion Planning | Beginner |
| Python + ROS 2 | Intermediate |

---

## 📚 Detaylı Rehber

Daha fazla bilgi için: **[LEARNING_GUIDE.md](LEARNING_GUIDE.md)**

Içerik:
- Hocaya sunum
- Teknik detaylar
- DH parametreleri
- Kinematics açıklaması
- Kod yapısı
- Sonraki aşamalar

---

## 🔧 Technical Details

### **Robot Specification**

| Parametre | Değer |
|-----------|-------|
| DOF | 6 (6 joint) |
| Reach | 1.3 m |
| Payload | 5 kg |
| Joint Type | Revolute |
| Base Type | Fixed |

### **Joint Limits**

```
Joint 1: ±180° (Z-axis rotation)
Joint 2: ±90°  (Shoulder)
Joint 3: ±120° (Elbow)
Joint 4: ±180° (Wrist roll)
Joint 5: ±110° (Wrist pitch)
Joint 6: ±180° (Tool rotation)
```

---

## 🎬 Demo Motion

Otomatik pick & place senaryo:

```
1. HOME POSITION (0s)       → Normal durumu
2. REACH FORWARD (2s)       → İleri uzanma
3. REACH DOWN (4s)          → Aşağı inme
4. GRASP (6s)               → Gripper kapat
5. LIFT (8s)                → Objeyi kaldır
6. RETURN HOME (10s)        → Geri dön
↻ Tekrar (12s)
```

---

## 🛠️ Troubleshooting

### "gazebo not found"
```bash
sudo apt install -y gazebo ros-humble-gazebo-ros
```

### "URDF parsing error"
```bash
# URDF validate et
check_urdf ~/abb_irb120_ros2/urdf/abb_irb120.urdf
```

### "ROS 2 node not found"
```bash
source ~/abb_irb120_ros2/install/setup.bash
```

---

## 📸 Screenshots

```
Terminal output + Gazebo simulation + RViz2 visualization
```

---

## 🎯 Sonraki Aşamalar

### **Phase 2: MoveIt 2 Integration**
- Inverse kinematics
- Motion planning
- Collision detection

### **Phase 3: Gripper Control**
- Gripper modeling
- Force feedback
- Grasp simulation

### **Phase 4: Real Hardware**
- ABB controller integration
- RAPID programming
- Real joint control

### **Phase 5: Drone Docking System**
- Vision system
- Autonomous drone catching
- Charge management

---

## 👨‍💻 Yazar

**Faruk Akpınar**
- TEKNOFEST İleri Otonom Sistemler
- İKA + ABB IRB 120 Projesi
- 2 Aralık 2026

---

## 📖 Kaynaklar

- [ROS 2 Documentation](https://docs.ros.org/)
- [Gazebo Tutorials](https://gazebosim.org/)
- [URDF Tutorial](http://wiki.ros.org/urdf/Tutorials)
- [MoveIt 2](https://moveit.ros.org/)

---

## 📝 Lisans

MIT License - Eğitim amaçlı kullanılabilir

---

**Son Güncelleme:** 2 Aralık 2026

✅ **Robot kolu ROS 2'de tamamen kontrol ediliyor!**
