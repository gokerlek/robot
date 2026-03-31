#!/bin/bash
# Gazebo Harmonic — VNC ile başlatır (port 5902)
# Kullanım: ./gazebo_vnc.sh
# Bağlantı: vnc://localhost:5902  (şifre: robot123)

set -e

IMAGE="robot_arm_ros2:humble"
PORT=5902

# Eski container temizle
docker rm -f robot_arm_gazebo 2>/dev/null || true

echo "Gazebo başlatılıyor (VNC port $PORT)..."
docker run -d \
  --name robot_arm_gazebo \
  -p 127.0.0.1:${PORT}:${PORT} \
  -v "$(pwd)/ros2_ws:/root/ros2_ws" \
  -e ROS_DOMAIN_ID=0 \
  -e GZ_VERSION=harmonic \
  "$IMAGE" \
  bash /root/ros2_ws/start_gazebo.sh

echo ""
echo "Container başlatıldı. VNC bağlantısı için:"
echo "  open vnc://localhost:${PORT}"
echo "  Şifre: robot123"
echo ""
echo "Log takibi:"
echo "  docker logs -f robot_arm_gazebo"
