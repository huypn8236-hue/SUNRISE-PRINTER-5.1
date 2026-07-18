[app]
# --- Thông tin ứng dụng ---
title = Order Printer
package.name = orderprinter
package.domain = org.example

# --- File nguồn ---
source.dir = .
source.include_exts = py,png,jpg,jpeg,ttf,xml,json
icon.filename = %(source.dir)s/icon.png

# --- Phiên bản ---
version = 1.0.0

# --- Hiển thị ---
orientation = portrait
fullscreen = 0

# --- Thư viện yêu cầu ---
# ⚡ Dành riêng cho Android (Bluetooth + giao diện Kivy + Wi-Fi)
requirements = python3,kivy,pyjnius,pillow,plyer,certifi,pyzbar

# --- Quyền Android ---
# 🟢 Thêm INTERNET + ACCESS_NETWORK_STATE để in Wi-Fi hoạt động
android.permissions = INTERNET,ACCESS_NETWORK_STATE,BLUETOOTH,BLUETOOTH_ADMIN,BLUETOOTH_CONNECT,BLUETOOTH_SCAN,ACCESS_FINE_LOCATION,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE,CAMERA,VIBRATE

# === SỬ DỤNG FILE MANIFEST TỰ TẠO ===
android.manifest = android-manifest.xml

# === THÊM DÒNG NÀY ĐỂ TẠO ĐÚNG MANIFEST ===
android.manifest.extra = <uses-feature android:name="android.hardware.camera" android:required="false" />

# === QUAN TRỌNG: CAMERA FEATURE (CHO PHÉP APP CHẠY TRÊN MÁY KHÔNG CÓ CAMERA) ===
android.manifest.extra = 
    <uses-feature android:name="android.hardware.camera" android:required="false" />
    <uses-feature android:name="android.hardware.camera.autofocus" android:required="false" />

# === LIBZBAR (BẮT BUỘC CHO PYZBAR TRÊN ANDROID) ===
android.add_src = libzbar

# --- Tài nguyên đính kèm ---
# android.add_assets = arial.ttf,wifi_printers.json
# ⚠️ Không cần *.pdf — PDF được tạo runtime, không nên đóng gói sẵn

# --- Màn hình khởi động ---
presplash.filename = %(source.dir)s/icon.png
android.presplash_color = #FFFFFF

# --- Android SDK / NDK ---
android.api = 33
android.minapi = 21
android.ndk = 25b
android.ndk_api = 21
android.archs = arm64-v8a,armeabi-v7a

# ⚙️ Dùng nhánh ổn định để tránh lỗi pip/setup.py
p4a.branch = develop

android.allow_backup = True

# --- Giảm kích thước APK ---
exclude_patterns = tests,docs,*.pyc,*.pyo,*.md,__pycache__,.git

# --- Môi trường ---
environment = 
    PYTHONOPTIMIZE=2
    KIVY_METRICS_DENSITY=2

# ============================================================
# ⭐ PHẦN THÊM MỚI (CHỈ SỬA 1 DÒNG)
# ============================================================

# 1. Thêm ZXing và ML Kit cho scan QR
# ⭐ SỬA: Bỏ com.google.zxing:android-core:3.5.1 (không tồn tại)
android.gradle_dependencies = \
    com.google.mlkit:barcode-scanning:17.2.0, \
    com.google.zxing:core:3.5.1, \
    com.google.android.gms:play-services-base:18.2.0, \
    com.google.android.gms:play-services-tasks:18.0.2, \
    androidx.core:core:1.9.0

# 2. Meta-data cho ML Kit
android.manifest.meta_data = [
    ('com.google.mlkit.vision.DEPENDENCIES', 'barcode_scanning')
]

# 3. Repositories cho Gradle
android.gradle_repositories = {
    'google': 'https://maven.google.com',
    'mavenCentral': 'https://repo.maven.apache.org/maven2'
}

[buildozer]
log_level = 2
warn_on_root = 1
android.accept_sdk_license = True
android.enable_androidx = True