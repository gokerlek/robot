#!/bin/bash
# Rosbridge — Web UI için WebSocket sunucusu (port 9090)
# Kullanım: ./rosbridge.sh
# Web UI: http://localhost:3000

set -e

IMAGE="robot_arm_ros2:humble"

# Eski container temizle
docker rm -f robot_arm_rosbridge 2>/dev/null || true

echo "Rosbridge başlatılıyor (port 9090)..."
docker run -d \
  --name robot_arm_rosbridge \
  -p 127.0.0.1:9090:9090 \
  -v "$(pwd)/ros2_ws:/root/ros2_ws" \
  -e ROS_DOMAIN_ID=0 \
  "$IMAGE" \
  bash /root/ros2_ws/start_rosbridge.sh

echo ""
echo "Rosbridge çalışıyor: ws://localhost:9090"
echo ""
echo "Web UI başlatmak için ayrı terminalde:"
echo "  cd web_ui && npm install && npm run dev"
echo "  → http://localhost:3000"
echo ""
echo "Log takibi:"
echo "  docker logs -f robot_arm_rosbridge"
