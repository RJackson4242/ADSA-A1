function(target_apply_warnings TARGET_NAME)
    set(COMMON_WARNINGS
        -Wall
        -Wextra
        -Wpedantic
        -Wshadow
        -Wconversion
        -Wnon-virtual-dtor
        -Wcast-align
        -Wunused
        -Woverloaded-virtual
        -Wnull-dereference
    )

    # Apply configuration-specific flags
    target_compile_options(${TARGET_NAME} PRIVATE
        $<$<CONFIG:Release>:-O3 -march=native>
        $<$<CONFIG:Debug>:-g -O0>
        ${COMMON_WARNINGS}
    )

    # Optional Sanitizer Toggle (Run: cmake -DENABLE_SANITIZERS=ON ..)
    option(ENABLE_SANITIZERS "Enable ASan and UBSan in Debug builds" OFF)
    if(ENABLE_SANITIZERS)
        target_compile_options(${TARGET_NAME} PRIVATE -fsanitize=address,undefined -fno-omit-frame-pointer)
        target_link_options(${TARGET_NAME} PRIVATE -fsanitize=address,undefined)
    endif()
endfunction()