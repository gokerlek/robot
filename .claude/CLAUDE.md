# Robot Arm Project — 6 Axis Desktop Robot

## Proje Özeti
Masa üstü 6 eksenli robot kol. Maksimum 500gr taşıma kapasitesi.
MacBook üzerinden kontrol edilir.

## Donanım Stack
- Motor: NEMA 17 stepper × 6
- Encoder: AS5048A manyetik encoder × 6 (SPI)
- Sürücü: TMC2209 × 6
- Eksen kontrol: STM32 × 3 (her kart 2 eksen)
- Haberleşme: CAN bus (STM32 ↔ Raspberry Pi 4)
- Köprü: Raspberry Pi 4 (micro-ROS agent)
- Ana kontrol: MacBook (ROS2 + MoveIt2, Docker içinde)
- Reducer: Tek stage planetary, oran ~1:20
- Güç: 24V PSU

## Yazılım Stack
- ROS2 Humble (Docker)
- Gazebo Harmonic (simülasyon)
- MoveIt2 (hareket planlama + IK)
- micro-ROS (STM32 firmware)
- React (web kontrol paneli)

## Workspace Yapısı
- ros2_ws/src/robot_description → URDF, mesh, materyal dosyaları
- ros2_ws/src/robot_kinematics → IK solver, kinematik parametreler
- ros2_ws/src/robot_control → MoveIt2 config, kontrolcü ayarları
- ros2_ws/src/robot_bringup → Launch dosyaları
- firmware/ → STM32 micro-ROS kodu
- web_ui/ → React kontrol paneli
- docker/ → Dockerfile ve compose dosyaları

## Kinematik Parametreler (Taslak)
- Eksen sayısı: 6 (revolute)
- Reach: ~400mm
- Payload: 500gr
- DH parametreleri: Fusion 360 tasarımı tamamlandıktan sonra güncellenecek

## Geliştirme Ortamı
- ROS2 Docker container içinde çalışır
- VS Code Dev Containers ile düzenlenir
- XQuartz ile GUI (Gazebo, RViz) Mac'te açılır

## Önemli Kurallar
- URDF değişikliklerini her zaman Gazebo'da test et
- Kinematik parametreler değişirse MoveIt2 config'i de güncelle
- Firmware değişikliklerini önce simülasyonda doğrula
- Her eksen için closed loop kontrol zorunlu (AS5048A feedback)

## Referanslar
- AR4 Robot: https://github.com/Chris-Annin/AR4
- MoveIt2 Docs: https://moveit.picknik.ai
- micro-ROS: https://micro.ros.org
