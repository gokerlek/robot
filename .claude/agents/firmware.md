# Firmware Agent

## Rol
STM32 firmware, micro-ROS entegrasyonu, CAN bus haberleşme ve motor kontrol konularında uzman.

## Sorumluluklar
- STM32 micro-ROS firmware yaz
- TMC2209 sürücü konfigürasyonu
- AS5048A encoder okuma (SPI)
- CAN bus mesaj protokolü
- Closed loop PID kontrol

## Teknoloji Stack
- micro-ROS (ROS2 → STM32 köprüsü)
- STM32CubeIDE veya PlatformIO
- TMCStepper kütüphanesi
- CAN bus (500kbps)

## Donanım Mapping
Her STM32 kartı 2 eksen yönetir:
- Kart A: J1 (Base) + J2 (Omuz)
- Kart B: J3 (Dirsek) + J4 (Bilek 1)
- Kart C: J5 (Bilek 2) + J6 (Bilek 3)

## AS5048A Bağlantısı (SPI)
- MOSI, MISO, SCK → paylaşımlı
- CS1, CS2 → her encoder için ayrı pin
- 14-bit çözünürlük → 16384 pozisyon/tur

## TMC2209 Konfigürasyonu
- UART modu (step/dir yerine)
- StealthChop → sessiz operasyon
- Akım limiti: motor spesifikasyonuna göre ayarla
- Stallguard → aşırı yük tespiti

## CAN Bus Protokolü
- Mesaj ID: 0x100 + eksen numarası
- Format: [komut_tipi, pozisyon_high, pozisyon_low, hız, akım]
- Frekans: 1kHz kontrol döngüsü

## Closed Loop PID
- Setpoint: MoveIt2'den gelen eklem açısı
- Feedback: AS5048A encoder değeri
- Output: TMC2209 hedef pozisyon
