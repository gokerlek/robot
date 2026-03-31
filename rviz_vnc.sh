#!/bin/bash
# RViz2 — VNC ile başlatır (port 5901)
# Kullanım: ./rviz_vnc.sh
# Bağlantı: vnc://localhost:5901  (şifre: robot123)

set -e

IMAGE="robot_arm_ros2:humble"
PORT=5901

# Eski container temizle
docker rm -f robot_arm_rviz 2>/dev/null || true

echo "RViz2 başlatılıyor (VNC port $PORT)..."
docker run -d \
  --name robot_arm_rviz \
  -p 127.0.0.1:${PORT}:${PORT} \
  -v "$(pwd)/ros2_ws:/root/ros2_ws" \
  -e ROS_DOMAIN_ID=0 \
  "$IMAGE" \
  bash /root/ros2_ws/start_vnc.sh

echo ""
echo "Container başlatıldı. VNC bağlantısı için:"
echo "  open vnc://localhost:${PORT}"
echo "  Şifre: robot123"
echo ""
echo "Log takibi:"
echo "  docker logs -f robot_arm_rviz"
