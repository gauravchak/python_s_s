#include <functional>
#include <iostream>
#include <string>
#include <vector>

int find_sum_of_even(const std::vector<int>& nums) {
    int total = 0;
    for (unsigned int i = 0; i < nums.size(); i ++){
        if (nums[i] %2 == 0){
            total += nums[i];
        }
    }
    return total;
}

class TestRunner {
public:
    void expect_eq(int actual, int expected, const std::string& label) {
        if (actual != expected) {
            current_failures_.push_back(label + ": expected " +
                                        std::to_string(expected) + ", got " +
                                        std::to_string(actual));
        }
    }

    void expect_vec_eq(const std::vector<int>& actual,
                       const std::vector<int>& expected,
                       const std::string& label) {
        if (actual != expected) {
            current_failures_.push_back(label + ": expected " +
                                        format_vec(expected) + ", got " +
                                        format_vec(actual));
        }
    }

    void run(const std::string& name, const std::function<void()>& test_fn) {
        ++total_;
        current_failures_.clear();
        std::cout << name << " ... ";
        test_fn();
        if (!current_failures_.empty()) {
            ++failed_;
            std::cout << "FAIL\n";
            for (const auto& msg : current_failures_) {
                std::cout << "  " << msg << '\n';
            }
        } else {
            ++passed_;
            std::cout << "ok\n";
        }
    }

    int summary() const {
        std::cout << "\nRan " << total_ << " tests: " << passed_
                  << " passed, " << failed_ << " failed\n";
        return failed_ == 0 ? 0 : 1;
    }

private:
    static std::string format_vec(const std::vector<int>& vec) {
        std::string out = "{";
        for (std::size_t i = 0; i < vec.size(); ++i) {
            if (i > 0) {
                out += ", ";
            }
            out += std::to_string(vec[i]);
        }
        out += "}";
        return out;
    }

    int total_ = 0;
    int passed_ = 0;
    int failed_ = 0;
    std::vector<std::string> current_failures_;
};

int main() {
    TestRunner runner;

    runner.run("test_empty_list", [&]() {
        runner.expect_eq(find_sum_of_even({}), 0, "find_sum_of_even({})");
    });

    runner.run("test_single_even", [&]() {
        runner.expect_eq(find_sum_of_even({4}), 4, "find_sum_of_even({4})");
        runner.expect_eq(find_sum_of_even({0}), 0, "find_sum_of_even({0})");
        runner.expect_eq(find_sum_of_even({-6}), -6, "find_sum_of_even({-6})");
    });

    runner.run("test_single_odd", [&]() {
        runner.expect_eq(find_sum_of_even({7}), 0, "find_sum_of_even({7})");
        runner.expect_eq(find_sum_of_even({-3}), 0, "find_sum_of_even({-3})");
    });

    runner.run("test_mixed_positive_numbers", [&]() {
        runner.expect_eq(find_sum_of_even({1, 2, 3, 4, 5, 6}), 12,
                         "find_sum_of_even({1, 2, 3, 4, 5, 6})");
    });

    runner.run("test_all_even_numbers", [&]() {
        runner.expect_eq(find_sum_of_even({2, 4, 6, 8}), 20,
                         "find_sum_of_even({2, 4, 6, 8})");
    });

    runner.run("test_all_odd_numbers", [&]() {
        runner.expect_eq(find_sum_of_even({1, 3, 5, 7, 9}), 0,
                         "find_sum_of_even({1, 3, 5, 7, 9})");
    });

    runner.run("test_negative_numbers", [&]() {
        runner.expect_eq(find_sum_of_even({-4, -3, -2, -1}), -6,
                         "find_sum_of_even({-4, -3, -2, -1})");
    });

    runner.run("test_mixed_positive_negative_and_zero", [&]() {
        runner.expect_eq(find_sum_of_even({-10, -5, 0, 3, 4, 6}), 0,
                         "find_sum_of_even({-10, -5, 0, 3, 4, 6})");
    });

    runner.run("test_duplicate_numbers", [&]() {
        runner.expect_eq(find_sum_of_even({2, 2, 2, 3, 3}), 6,
                         "find_sum_of_even({2, 2, 2, 3, 3})");
    });

    runner.run("test_zeros", [&]() {
        runner.expect_eq(find_sum_of_even({0, 0, 0}), 0,
                         "find_sum_of_even({0, 0, 0})");
        runner.expect_eq(find_sum_of_even({0, 1, 2}), 2,
                         "find_sum_of_even({0, 1, 2})");
    });

    runner.run("test_large_numbers", [&]() {
        runner.expect_eq(
            find_sum_of_even({1'000'000'000, 1'000'000'001, -1'000'000'000, 2}),
            2,
            "find_sum_of_even({1'000'000'000, 1'000'000'001, -1'000'000'000, 2})");
    });

    runner.run("test_does_not_mutate_input", [&]() {
        std::vector<int> nums = {1, 2, 3, 4};
        find_sum_of_even(nums);
        runner.expect_vec_eq(nums, {1, 2, 3, 4}, "nums after call");
    });

    return runner.summary();
}
