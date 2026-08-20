#include <gtest/gtest.h>

// run "ctest --test-dir build --output-on-failure" after build

auto add(int first, int second) -> int {
    return first + second;
}

// TEST(SuiteName, TestName)
TEST(MathUtilsTest, BasicAddition) {
    EXPECT_EQ(add(2, 3), 5);
    EXPECT_NE(add(2, 2), 5);
}

TEST(MathUtilsTest, NegativeNumbers) {
    EXPECT_EQ(add(-1, -1), -2);
    EXPECT_GT(add(5, -2), 0);
}