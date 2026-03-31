#!/bin/bash
# Rosbridge WebSocket sunucusu — Web UI bağlantısı için
# Port: 9090

set -e

echo "[1/2] ROS2 ortami yukleniyor..."
source /opt/ros/humble/setup.bash
source /root/ros2_ws/install/setup.bash

echo "[2/2] Rosbridge baslatiliyor (port 9090)..."
echo "=== ROSBRIDGE_READY: ws://localhost:9090 ==="
ros2 launch rosbridge_server rosbridge_websocket_launch.xml port:=9090
