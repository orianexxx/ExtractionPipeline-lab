# CMake minimum version
cmake_minimum_required(VERSION 3.15)

# Project name and C++ standard
project(VideoCropper LANGUAGES CXX)
set(CMAKE_CXX_STANDARD 11)
set(CMAKE_CXX_STANDARD_REQUIRED True)

# Find CUDA Toolkit
# This will locate CUDA and provide variables like CUDA_INCLUDE_DIRS and CUDA_LIBRARIES
find_package(CUDA REQUIRED)

# Find FFmpeg libraries
# You might need to set FFMPEG_DIR to the root of your FFmpeg installation
# if it's not in a standard system path.
# Example: set(FFMPEG_DIR "/path/to/your/ffmpeg_build_or_install_dir")
find_package(PkgConfig REQUIRED)
pkg_check_modules(AVCODEC REQUIRED libavcodec)
pkg_check_modules(AVFORMAT REQUIRED libavformat)
pkg_check_modules(AVUTIL REQUIRED libavutil)
pkg_check_modules(SWSCALE REQUIRED libswscale) # Though not used in this simple example, good to include

# Add executable
add_executable(src/main.cpp)

# Link FFmpeg libraries
target_link_libraries(video_cropper_app
    PRIVATE
    ${AVCODEC_LIBRARIES}
    ${AVFORMAT_LIBRARIES}
    ${AVUTIL_LIBRARIES}
    ${SWSCALE_LIBRARIES}
)

# Link CUDA libraries (e.g., cuda, cudart)
# find_package(CUDA) automatically sets up CUDA_LIBRARIES
# For nvcuvid, you might need to link it explicitly if not handled by FFmpeg's pkg-config
# On some systems, libnvcuvid is part of the NVIDIA driver installation
# and might be found in /usr/lib/x86_64-linux-gnu/ or similar.
# You might need to add: target_link_libraries(video_cropper_app PRIVATE nvcuvid)
# For now, let's rely on FFmpeg linking it if necessary.
# If you built FFmpeg with --enable-cuda-nvcc, it should handle linking CUDA runtime.

target_include_directories(video_cropper_app
    PRIVATE
    ${AVCODEC_INCLUDE_DIRS}
    ${AVFORMAT_INCLUDE_DIRS}
    ${AVUTIL_INCLUDE_DIRS}
    ${SWSCALE_INCLUDE_DIRS}
    ${CUDA_INCLUDE_DIRS} # Include CUDA headers
)

# If using CUDA runtime in your .cpp files directly (not just through FFmpeg)
# you might need to enable CUDA language for the target or link CUDA::cudart
# For this example, FFmpeg handles CUDA interaction.

# Print paths for debugging (optional)
message(STATUS "AVCODEC_INCLUDE_DIRS: ${AVCODEC_INCLUDE_DIRS}")
message(STATUS "AVCODEC_LIBRARIES: ${AVCODEC_LIBRARIES}")
message(STATUS "CUDA_INCLUDE_DIRS: ${CUDA_INCLUDE_DIRS}")
message(STATUS "CUDA_LIBRARIES: ${CUDA_LIBRARIES}") # This usually points to cudart, etc.
