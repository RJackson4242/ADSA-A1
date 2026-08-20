#pragma once
#include <string_view>

namespace core {
    [[nodiscard]] constexpr std::string_view get_greeting() noexcept {
        return "Hello World.";
    }
}