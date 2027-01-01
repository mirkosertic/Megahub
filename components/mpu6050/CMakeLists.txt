set(mpu6050_root "${CMAKE_SOURCE_DIR}/components/vendor/mpu6050/src")

file(GLOB mpu6050_sources CONFIGURE_DEPENDS "${mpu6050_root}/*.cpp")

idf_component_register(
    SRCS ${mpu6050_sources}
    INCLUDE_DIRS "${mpu6050_root}"
    REQUIRES arduino
)
