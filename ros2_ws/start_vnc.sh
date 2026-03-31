#!/bin/bash
set -e

echo "[1/4] Paketler kuruluyor..."
apt-get update -qq 2>/dev/null
apt-get install -y -qq xvfb x11vnc 2>/dev/null
echo "[2/4] Xvfb baslatiliyor..."
Xvfb :99 -screen 0 1280x1024x24 -ac +extension GLX &
sleep 3

echo "[3/4] VNC sunucu baslatiliyor (port 5901)..."
x11vnc -display :99 -passwd robot123 -forever -bg -rfbport 5901 -quiet 2>/dev/null || true
sleep 1

export DISPLAY=:99
export LIBGL_ALWAYS_SOFTWARE=1
export GALLIUM_DRIVER=llvmpipe
export MESA_GL_VERSION_OVERRIDE=3.3

echo "[4/4] ROS2 ortami yukleniyor..."
source /opt/ros/humble/setup.bash
source /root/ros2_ws/install/setup.bash

echo "=== VNC_READY: localhost:5901 ==="
echo "=== RViz2 baslatiliyor... ==="
ros2 launch robot_description display.launch.py
