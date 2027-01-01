set(sc16is752_root "${CMAKE_SOURCE_DIR}/components/vendor/SC16IS752")

idf_component_register(
    SRCS "${sc16is752_root}/SC16IS752.cpp"
    INCLUDE_DIRS "${sc16is752_root}"
    REQUIRES arduino
)
