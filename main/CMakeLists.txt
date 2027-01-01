file(GLOB_RECURSE app_sources CONFIGURE_DEPENDS
    "${CMAKE_SOURCE_DIR}/src/*.c"
    "${CMAKE_SOURCE_DIR}/src/*.cpp"
    "${CMAKE_SOURCE_DIR}/lib/*/src/*.c"
    "${CMAKE_SOURCE_DIR}/lib/*/src/*.cpp"
)

list(FILTER app_sources EXCLUDE REGEX "/lib/lua/src/lua\\.c$")

set(app_include_dirs "${CMAKE_SOURCE_DIR}/src" "${CMAKE_BINARY_DIR}/generated")
file(GLOB lib_include_dirs LIST_DIRECTORIES true "${CMAKE_SOURCE_DIR}/lib/*/include")
file(GLOB lib_source_dirs LIST_DIRECTORIES true "${CMAKE_SOURCE_DIR}/lib/*/src")
list(APPEND app_include_dirs ${lib_include_dirs} ${lib_source_dirs})

idf_component_register(
    SRCS ${app_sources}
    INCLUDE_DIRS ${app_include_dirs}
    REQUIRES
        arduino
        arduinojson
        bt
        fastled
        mpu6050
        nvs_flash
        sc16is752
        PsychicHttp
)

target_compile_options(${COMPONENT_LIB} PRIVATE
    $<$<COMPILE_LANGUAGE:CXX>:-std=gnu++17>
    -Os
    -Wno-unused-variable
    -Wno-unused-but-set-variable
    -Wno-unused-function
    -Wno-format-extra-args
    -Wno-maybe-uninitialized
)

target_compile_definitions(${COMPONENT_LIB} PRIVATE
    CORE_DEBUG_LEVEL=2
    DEBUG_ESP_PORT=Serial
    BOARD_HAS_PSRAM
)
