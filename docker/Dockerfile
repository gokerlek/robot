FROM arm64v8/ros:humble

ARG DEBIAN_FRONTEND=noninteractive

# ── apt güvenilirlik ayarları (ağ sorunlarına karşı retry + IPv4) ───────────
RUN echo 'Acquire::Retries "5";'      > /etc/apt/apt.conf.d/80-retries \
 && echo 'Acquire::ForceIPv4 "true";' > /etc/apt/apt.conf.d/99force-ipv4

# ── Temel araçlar + ROS paketleri ───────────────────────────────────────────
RUN apt-get update && apt-get install -y --no-install-recommends \
    # Geliştirme araçları
    python3-pip \
    python3-colcon-common-extensions \
    python3-rosdep \
    python3-vcstool \
    python3-argcomplete \
    git curl wget vim nano \
    build-essential \
    # URDF / description
    ros-humble-xacro \
    ros-humble-robot-state-publisher \
    ros-humble-joint-state-publisher \
    ros-humble-joint-state-publisher-gui \
    # Görselleştirme
    ros-humble-rviz2 \
    # ros2_control stack
    ros-humble-ros2-control \
    ros-humble-ros2-controllers \
    ros-humble-controller-manager \
    # MoveIt2
    ros-humble-moveit \
    # TF yardımcıları
    ros-humble-tf2-tools \
    ros-humble-tf2-ros \
    # Web UI köprüsü
    ros-humble-rosbridge-suite \
    # GUI (VNC + sanal ekran — Apple Silicon Mac için)
    xvfb \
    x11vnc \
 && rm -rf /var/lib/apt/lists/*

# ── Gazebo Harmonic + ROS2 köprüsü ──────────────────────────────────────────
RUN curl -fsSL https://packages.osrfoundation.org/gazebo.gpg \
      -o /usr/share/keyrings/pkgs-osrf-archive-keyring.gpg \
 && echo "deb [arch=$(dpkg --print-architecture) \
     signed-by=/usr/share/keyrings/pkgs-osrf-archive-keyring.gpg] \
     http://packages.osrfoundation.org/gazebo/ubuntu-stable \
     $(. /etc/os-release && echo $UBUNTU_CODENAME) main" \
     | tee /etc/apt/sources.list.d/gazebo-stable.list > /dev/null \
 && apt-get update && apt-get install -y --no-install-recommends \
    gz-harmonic \
    ros-humble-ros-gz \
 && rm -rf /var/lib/apt/lists/*

# ── Shell ortamı ────────────────────────────────────────────────────────────
RUN echo "source /opt/ros/humble/setup.bash" >> /root/.bashrc \
 && echo "[ -f /root/ros2_ws/install/setup.bash ] && source /root/ros2_ws/install/setup.bash" \
    >> /root/.bashrc \
 && echo "export ROS_DOMAIN_ID=0" >> /root/.bashrc \
 && echo "export GZ_VERSION=harmonic" >> /root/.bashrc

WORKDIR /root/ros2_ws

# Temel imajın entrypoint'i (/ros_entrypoint.sh) ROS'u kaynaklar
CMD ["bash"]
