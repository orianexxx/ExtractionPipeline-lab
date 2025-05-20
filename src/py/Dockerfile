FROM nvidia/cuda:12.4.1-devel-ubuntu22.04

# Ensure NVIDIA libraries are discoverable and capabilities are set
ENV NVIDIA_VISIBLE_DEVICES=all
ENV NVIDIA_DRIVER_CAPABILITIES=compute,utility,video
# Standard NVIDIA paths and CUDA toolkit paths
ENV LD_LIBRARY_PATH=/usr/local/nvidia/lib:/usr/local/nvidia/lib64:/usr/local/cuda/lib64:/usr/local/cuda/extras/CUPTI/lib64:${LD_LIBRARY_PATH}
ENV PATH=/usr/local/cuda/bin:${PATH}

# ---- System & FFmpeg Build Dependencies ------------------------------------
RUN apt-get update && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        # FFmpeg build dependencies (from your script)
        autoconf automake build-essential cmake libtool pkg-config \
        yasm texinfo zlib1g-dev libnuma-dev libopus-dev libx264-dev libx265-dev \
        libbz2-dev liblzma-dev \
        # Other dependencies
        git curl ca-certificates python3 python3-pip awscli \
        libsm6 libxext6 libxrender-dev libgl1-mesa-glx libglib2.0-0 libopencv-dev \
        findutils wget \
    && rm -rf /var/lib/apt/lists/*

# ---- Build and Install NVIDIA Codec Headers -------------------------------
# Using a specific tag for nv-codec-headers compatible with FFmpeg n6.1.1 and CUDA 12.x
ENV NV_CODEC_HEADERS_VERSION=n12.1.14.0
WORKDIR /tmp
RUN git clone --depth 1 --branch ${NV_CODEC_HEADERS_VERSION} https://github.com/FFmpeg/nv-codec-headers.git && \
    cd nv-codec-headers && \
    make && \
    make install && \
    # Ensure headers are in a standard include path if needed, though /usr/local/include should be default
    cp /usr/local/include/ffnvcodec/*.h /usr/local/include/
WORKDIR /

# ---- Build and Install FFmpeg from Source with CUDA -----------------------
# Using a specific stable tag for reproducibility, adjust if needed
ENV FFMPEG_VERSION=n6.1.1
WORKDIR /tmp
RUN git clone --depth 1 --branch ${FFMPEG_VERSION} https://git.ffmpeg.org/ffmpeg.git ffmpeg_src && \
    cd ffmpeg_src && \
    export PKG_CONFIG_PATH="/usr/local/lib/pkgconfig:${PKG_CONFIG_PATH}" && \
    ./configure \
      --prefix="/usr/local" \
      --enable-cuda-nvcc \
      --enable-libnpp \
      --enable-nvdec \
      --enable-nvenc \
      --extra-cflags="-I/usr/local/cuda/include -I/usr/local/include" \
      --extra-ldflags="-L/usr/local/cuda/lib64 -L/usr/local/lib" \
      --disable-debug \
      --enable-gpl \
      --enable-nonfree \
      --enable-shared \
      # Add other codecs/features as needed, e.g.:
      --enable-libx264 \
      --enable-libx265 \
      --enable-libopus \
    && \
    make -j$(nproc) && \
    make install && \
    ldconfig && \
    cd / && \
    rm -rf /tmp/ffmpeg_src /tmp/nv-codec-headers

# ---- Diagnostic step: Check for the library and LD_LIBRARY_PATH ----
# This will now check the FFmpeg we just built
RUN echo "LD_LIBRARY_PATH is: $LD_LIBRARY_PATH" && \
    echo "Searching for libnvcuvid.so.1:" && \
    (find / -name "libnvcuvid.so.1" -print -quit 2>/dev/null || echo "libnvcuvid.so.1 not found during build") && \
    echo "Searching for libnvidia-encode.so.1:" && \
    (find / -name "libnvidia-encode.so.1" -print -quit 2>/dev/null || echo "libnvidia-encode.so.1 not found during build") && \
    echo "Checking ffmpeg version (custom build):" && \
    /usr/local/bin/ffmpeg -version && \
    echo "Checking ffmpeg linkage for cuvid and nvenc (custom build):" && \
    (ldd $(which ffmpeg) | grep -E 'cuvid|nvenc|nvidia|cuda|npp' || echo "ffmpeg not dynamically linked against cuvid/nvenc/nvidia/cuda/npp libs (or ldd not showing)")


# ---- Python ---------------------------------------------------------------
COPY requirements.txt /tmp/
RUN pip install --no-cache-dir -r /tmp/requirements.txt

# ---- Code -----------------------------------------------------------------
WORKDIR /app
COPY crop_n_frame.py  ./
COPY entrypoint.py    ./

ENV PYTHONUNBUFFERED=1
# Ensure the custom ffmpeg is found
ENV PATH=/usr/local/bin:${PATH}
ENTRYPOINT ["python3","entrypoint.py"]
