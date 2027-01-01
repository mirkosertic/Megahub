cmake_minimum_required(VERSION 3.24.0)

find_package(Python3 REQUIRED COMPONENTS Interpreter)

if(NOT MEGAHUB_SKIP_FRONTEND_BUILD AND NOT "$ENV{MEGAHUB_SKIP_FRONTEND_BUILD}")
    find_program(NPM_EXECUTABLE npm REQUIRED)
    if(NOT EXISTS "${CMAKE_CURRENT_LIST_DIR}/frontend/node_modules")
        message(FATAL_ERROR "Frontend dependencies are missing. Run 'npm ci' in frontend/ first.")
    endif()

    execute_process(
        COMMAND "${NPM_EXECUTABLE}" run build:all
        WORKING_DIRECTORY "${CMAKE_CURRENT_LIST_DIR}/frontend"
        COMMAND_ECHO STDOUT
        COMMAND_ERROR_IS_FATAL ANY
    )
endif()

execute_process(
    COMMAND "${Python3_EXECUTABLE}" "${CMAKE_CURRENT_LIST_DIR}/tools/generate_build_metadata.py"
            --root "${CMAKE_CURRENT_LIST_DIR}"
            --output "${CMAKE_BINARY_DIR}/generated"
    COMMAND_ERROR_IS_FATAL ANY
)

set(EXTRA_COMPONENT_DIRS
    "${CMAKE_CURRENT_LIST_DIR}/components/arduino"
    "${CMAKE_CURRENT_LIST_DIR}/components/fastled"
    "${CMAKE_CURRENT_LIST_DIR}/components/mpu6050"
    "${CMAKE_CURRENT_LIST_DIR}/components/sc16is752"
    "${CMAKE_CURRENT_LIST_DIR}/components/arduinojson"
)

include($ENV{IDF_PATH}/tools/cmake/project.cmake)
project(Megahub)
