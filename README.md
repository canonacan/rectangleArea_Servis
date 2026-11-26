# ROS 2 Dikdörtgen Alan Hesaplama Servisi

## Proje Hakkında

Bu proje, ROS 2 Humble kullanılarak Python ile geliştirilmiş bir dikdörtgen alan hesaplama servisidir.

Kullanıcıdan alınan genişlik ve yükseklik değerleri servis aracılığıyla sunucuya gönderilir. Sunucu alanı hesaplar ve sonucu istemciye iletir.

Projede ayrıca negatif değer kontrolü bulunmaktadır.

## Kullanılan Teknolojiler

- Ubuntu 22.04
- ROS 2 Humble
- Python
- CMake
- ROS 2 Services

## Proje Yapısı

```text
RectangleArea_Servis/
├── alan_interfaces/
│   ├── srv/
│   │   └── RectangleArea.srv
│   ├── CMakeLists.txt
│   └── package.xml
│
├── alan_py/
│   ├── alan_py/
│   │   ├── server.py
│   │   ├── client.py
│   │   └── __init__.py
│   ├── resource/
│   ├── setup.py
│   ├── setup.cfg
│   └── package.xml
│
├── ekran_görüntüleri/
└── README.md
```

## Servis Arayüzü

`alan_interfaces/srv/RectangleArea.srv`:

```text
float64 width
float64 height
---
float64 area
bool success
```

**İstek alanları:**
- `width`: Dikdörtgenin genişliği.
- `height`: Dikdörtgenin yüksekliği.

**Yanıt alanları:**
- `area`: Hesaplanan dikdörtgen alanı.
- `success`: İşlemin başarılı olup olmadığını belirtir.

## Projeyi İndirme

Terminali açarak GitHub deposunu klonlayın:

```bash
git clone https://github.com/canonacan/RectangleArea_Servis.git
```

Projeyi ROS 2 workspace'inizin `src` klasörüne indirmek için:

```bash
mkdir -p ~/robotik/ros2_ws/src
cd ~/robotik/ros2_ws/src
git clone https://github.com/canonacan/RectangleArea_Servis.git
```

## Derleme

ROS 2 Humble ortamını etkinleştirin:

```bash
source /opt/ros/humble/setup.bash
```

Workspace dizinine geçin:

```bash
cd ~/robotik/ros2_ws
```

Paketleri derleyin:

```bash
colcon build --packages-up-to alan_py
```

Derleme tamamlandıktan sonra:

```bash
source install/setup.bash
```

## Servisin Çalıştırılması

### 1. Servis Sunucusu

İlk terminalde:

```bash
cd ~/robotik/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run alan_py server
```

### 2. Servis İstemcisi

İkinci terminalde:

```bash
cd ~/robotik/ros2_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run alan_py client 10 5
```

**Beklenen çıktı:**

```text
Dikdortgenin alani: 50.0
```

## Negatif Değer Kontrolü (Bonus)

Proje kapsamında negatif genişlik veya yükseklik değerleri kontrol edilmektedir. Negatif değer girildiğinde işlem reddedilir.

Örnek:

```bash
ros2 run alan_py client -2 5
```

**Beklenen çıktı:**

```text
Hata: Negatif deger kabul edilmedi!
```

Bu durumda servis:

- `area = 0.0`
- `success = false`

yanıtını döndürür.

## Doğrudan Servis Çağrısı

Servis, ROS 2 terminal komutuyla da çağrılabilir:

```bash
ros2 service call /rectangle_area alan_interfaces/srv/RectangleArea "{width: 10.0, height: 5.0}"
```

**Beklenen yanıt:**

```text
area=50.0
success=True
```

## Testler

Proje aşağıdaki senaryolarla test edilmiştir:

1. Servis sunucusunun başlatılması.
2. İstemci üzerinden pozitif değerlerle alan hesaplanması.
3. Negatif değerlerin reddedilmesi.
4. ROS 2 komut satırı üzerinden doğrudan servis çağrısı.

Testlere ait ekran görüntüleri `ekran-goruntuleri` klasöründe bulunmaktadır.

## Geliştirici

**Muhammed Can Önaçan**

Konya Teknik Üniversitesi  
Yazılım Mühendisliği
