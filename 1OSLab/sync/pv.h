#pragma once

#include <semaphore>

class Semaphore {
public:
    // 有意不加 explicit，允许 Semaphore s = 1; 的写法。
    Semaphore(int initial) : sem_(initial) {}

    void acquire() { sem_.acquire(); }
    void release() { sem_.release(); }

private:
    std::counting_semaphore<> sem_;
};

inline void P(Semaphore& s) { s.acquire(); }
inline void V(Semaphore& s) { s.release(); }
