# CMake minimum version
cmake_minimum_required(VERSION 3.15)

# Project name and C++ standard
project(VideoCropper LANGUAGES CXX)
set(CMAKE_CXX_STANDARD 11)
set(CMAKE_CXX_STANDARD_REQUIRED True)

# Find CUDAToolkit (modern way)
find_package(CUDAToolkit REQUIRED)

# Find FFmpeg libraries using PkgConfig
find_package(PkgConfig REQUIRED)
pkg_check_modules(AVCODEC REQUIRED libavcodec)
pkg_check_modules(AVFORMAT REQUIRED libavformat)
pkg_check_modules(AVUTIL REQUIRED libavutil)
pkg_check_modules(SWSCALE REQUIRED libswscale)
pkg_check_modules(AVFILTER REQUIRED libavfilter) # Added libavfilter

# Add executable
add_executable(video_cropper_app src/main.cpp)

# Link FFmpeg libraries
target_link_libraries(video_cropper_app
    PRIVATE
    ${AVCODEC_LIBRARIES}
    ${AVFORMAT_LIBRARIES}
    ${AVUTIL_LIBRARIES}
    ${SWSCALE_LIBRARIES}
    ${AVFILTER_LIBRARIES} # Added libavfilter
)

# Link CUDA libraries
target_link_libraries(video_cropper_app PRIVATE CUDA::cudart)

# Include directories
target_include_directories(video_cropper_app
    PRIVATE
    ${AVCODEC_INCLUDE_DIRS}
    ${AVFORMAT_INCLUDE_DIRS}
    ${AVUTIL_INCLUDE_DIRS}
    ${SWSCALE_INCLUDE_DIRS}
    ${AVFILTER_INCLUDE_DIRS} # Added libavfilter
    ${CUDAToolkit_INCLUDE_DIRS}
)

# Print paths for debugging (optional)
message(STATUS "AVCODEC_INCLUDE_DIRS: ${AVCODEC_INCLUDE_DIRS}")
message(STATUS "AVCODEC_LIBRARIES: ${AVCODEC_LIBRARIES}")
message(STATUS "AVFILTER_INCLUDE_DIRS: ${AVFILTER_INCLUDE_DIRS}")
message(STATUS "AVFILTER_LIBRARIES: ${AVFILTER_LIBRARIES}")
message(STATUS "CUDAToolkit_INCLUDE_DIRS: ${CUDAToolkit_INCLUDE_DIRS}")
message(STATUS "CUDAToolkit_LIBRARIES: ${CUDAToolkit_LIBRARIES}")
message(STATUS "CUDA Version: ${CUDAToolkit_VERSION}")
