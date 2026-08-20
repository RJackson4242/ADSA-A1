cmake_minimum_required(VERSION 3.25)
project(cpp_template VERSION 0.1.0 LANGUAGES CXX)

# Export compilation database for clangd / VS Code
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

# Enforce Modern C++ Standard
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Include custom compiler configuration
include(${CMAKE_SOURCE_DIR}/cmake/CompilerFlags.cmake)

# Define Executable
add_executable(app_bin src/main.cpp)

# Public Include Directory
target_include_directories(app_bin PRIVATE include)

# Apply GCC/Clang warning flags and build options
target_apply_warnings(app_bin)

# Enable Threading & OpenMP
find_package(Threads REQUIRED)
find_package(OpenMP QUIET)

if(OpenMP_CXX_FOUND)
    target_link_libraries(app_bin PRIVATE OpenMP::OpenMP_CXX)
endif()

target_link_libraries(app_bin PRIVATE Threads::Threads)

include(FetchContent)
FetchContent_Declare(
  googletest
  URL https://github.com/google/googletest/archive/refs/tags/v1.14.0.zip
)

# For Windows MSVC runtime flexibility (good practice)
set(gtest_force_shared_crt ON CACHE BOOL "" FORCE)
FetchContent_MakeAvailable(googletest)

enable_testing()
add_executable(unit_tests tests/test_main.cpp)
target_link_libraries(unit_tests PRIVATE gtest_main)
include(GoogleTest)
gtest_discover_tests(unit_tests)