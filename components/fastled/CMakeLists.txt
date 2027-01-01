set(fastled_root "${CMAKE_SOURCE_DIR}/components/vendor/FastLED")

file(GLOB fastled_sources CONFIGURE_DEPENDS
    "${fastled_root}/src/*.cpp"
    "${fastled_root}/src/fl/*.cpp"
    "${fastled_root}/src/sensors/*.cpp"
    "${fastled_root}/src/platforms/arduino/*.cpp"
    "${fastled_root}/src/platforms/esp/32/*.cpp"
    "${fastled_root}/src/platforms/esp/32/rmt_5/*.cpp"
    "${fastled_root}/src/third_party/*/src/*.cpp"
    "${fastled_root}/src/third_party/*/src/*.c"
    "${fastled_root}/src/third_party/espressif/led_strip/src/*.c"
    "${fastled_root}/src/fx/*.cpp"
    "${fastled_root}/src/fx/**/*.cpp"
)

idf_component_register(
    SRCS ${fastled_sources}
    INCLUDE_DIRS
        "${fastled_root}/src"
        "${fastled_root}/src/third_party/espressif/led_strip/src"
    REQUIRES arduino esp_driver_rmt esp_lcd driver
)
