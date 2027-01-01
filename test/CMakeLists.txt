cmake_minimum_required(VERSION 3.16)
project(MegahubHostTests LANGUAGES C CXX)

include(CTest)
include(FetchContent)

FetchContent_Declare(
    unity
    GIT_REPOSITORY https://github.com/ThrowTheSwitch/Unity.git
    GIT_TAG v2.6.1
    GIT_SHALLOW TRUE
)
FetchContent_Declare(
    ArduinoJson
    GIT_REPOSITORY https://github.com/bblanchon/ArduinoJson.git
    GIT_TAG v7.4.3
    GIT_SHALLOW TRUE
)
FetchContent_MakeAvailable(unity ArduinoJson)

function(add_megahub_test test_name)
    add_executable(${test_name} "${test_name}/test_main.cpp")
    target_link_libraries(${test_name} PRIVATE unity)
    add_test(NAME ${test_name} COMMAND ${test_name})
endfunction()

add_megahub_test(test_alg)
add_megahub_test(test_btfragment)
add_megahub_test(test_dataset)
add_megahub_test(test_lumpparser)
add_megahub_test(test_mode)
add_megahub_test(test_configuration)
target_link_libraries(test_configuration PRIVATE ArduinoJson)

file(GLOB lua_sources CONFIGURE_DEPENDS "${PROJECT_SOURCE_DIR}/../lib/lua/src/*.c")
list(FILTER lua_sources EXCLUDE REGEX "/lua\\.c$")
add_executable(test_lua test_lua/test_main.cpp ${lua_sources})
target_include_directories(test_lua PRIVATE "${PROJECT_SOURCE_DIR}/../lib/lua/include")
target_link_libraries(test_lua PRIVATE unity m)
add_test(NAME test_lua COMMAND test_lua)
