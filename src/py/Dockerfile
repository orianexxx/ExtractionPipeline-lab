# Use NVIDIA’s CUDA base image with development tools
FROM nvidia/cuda:12.4.1-devel-ubuntu22.04

# Hint to nvidia-container-runtime what to expose
LABEL com.nvidia.volumes.needed="nvidia_driver"
ENV NVIDIA_VISIBLE_DEVICES=all
ENV NVIDIA_DRIVER_CAPABILITIES=compute,utility,video

# Ensure CUDA libs are on the loader’s path
ENV LD_LIBRARY_PATH=/usr/local/nvidia/lib:/usr/local/nvidia/lib64:/usr/local/cuda/extras/CUPTI/lib64:${LD_LIBRARY_PATH}
ENV PATH=/usr/local/cuda/bin:${PATH}

# ---- System & Build Dependencies ----
# Python, pip, build tools, and base FFmpeg build deps
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
    python3 python3-pip python3-setuptools \
    autoconf automake build-essential cmake libtool pkg-config \
    yasm texinfo zlib1g-dev libnuma-dev libopus-dev libx264-dev libx265-dev \
    libbz2-dev liblzma-dev git wget pkg-config libvpx-dev libfdk-aac-dev ninja-build \
  && rm -rf /var/lib/apt/lists/*

# ---- Custom FFmpeg Build ----
# Copy and run your FFmpeg installer script
# Assumes install_ffmpeg.sh handles CUDA toolkit paths and builds FFmpeg with NVENC/CUVID
COPY custom_ffmpeg.sh /tmp/install_ffmpeg.sh
RUN sed -i 's/^sudo //' /tmp/install_ffmpeg.sh && \
    chmod +x /tmp/install_ffmpeg.sh && \
    /tmp/install_ffmpeg.sh

# ---- Python Dependencies ----
WORKDIR /tmp
COPY requirements.txt ./
RUN python3 -m pip install --no-cache-dir -r requirements.txt

# ---- Application Code ----
WORKDIR /app
COPY crop_n_frame.py ./
COPY entrypoint.py   ./

# Keep logs unbuffered
ENV PYTHONUNBUFFERED=1
# Ensure custom-built ffmpeg in /usr/local/bin is picked up
ENV PATH=/usr/local/bin:${PATH}

ENTRYPOINT ["python3", "entrypoint.py"]
