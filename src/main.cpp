#include <iostream>
#include "core/utils.hpp"

auto main() -> int {
    std::cout << core::get_greeting() << '\n';
    return 0;
}