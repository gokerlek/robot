#!/bin/bash
# RViz2 başlatıcı — terminalden: bash ~/Documents/robot/rviz.sh
#
# XQuartz TCP bağlantısı + Mesa software rendering (llvmpipe)
# XQuartz kurulumu: defaults write org.xquartz.X11 nolisten_tcp -bool false

export DISPLAY=:0
xhost +127.0.0.1 2>/dev/null
xhost +local:docker 2>/dev/null

# xauth cookie'yi family-independent yap (container farklı hostname)
XAUTH_TEMP=$(mktemp /tmp/.docker.xauth.XXXXXX)
touch "$XAUTH_TEMP"
xauth nlist "$DISPLAY" 2>/dev/null | sed 's/^..../ffff/' | xauth -f "$XAUTH_TEMP" nmerge - 2>/dev/null

cd "$(dirname "$0")/docker"
docker compose run --rm \
  -e DISPLAY=host.docker.internal:0 \
  -e XAUTHORITY=/tmp/.docker.xauth \
  -e LIBGL_ALWAYS_SOFTWARE=1 \
  -e GALLIUM_DRIVER=llvmpipe \
  -e MESA_GL_VERSION_OVERRIDE=3.3 \
  -v "${XAUTH_TEMP}:/tmp/.docker.xauth:ro" \
  ros2 \
  bash -c 'source /opt/ros/humble/setup.bash && source /root/ros2_ws/install/setup.bash && ros2 launch robot_description display.launch.py'

rm -f "$XAUTH_TEMP"
