#include "pv.h"
#include <iostream>
#include <thread>

constexpr int kPhilosophers = 5;
constexpr int kRounds = 3;
Semaphore room = 4;
Semaphore chopsticks[5] = {Semaphore{1}, Semaphore{1}, Semaphore{1},
                           Semaphore{1}, Semaphore{1}};

// TODO: 声明筷子和其他需要的同步对象，并填写初值。

void philosopher(int id) {
  (void)id; // 占位；用上 id 后可以删掉这行。
  for (int i = 0; i < kRounds; ++i) {
    // TODO: 拿筷子、吃饭（打印 id）、放筷子；想办法避免死锁。
    P(room);
    P(chopsticks[(id + 1) % kPhilosophers]);
    P(chopsticks[id]);
    std::cout << id << std::endl;
    V(chopsticks[(id + 1) % kPhilosophers]);
    V(chopsticks[id]);
    V(room);
  }
}

int main() {
  std::thread threads[kPhilosophers];
  for (int i = 0; i < kPhilosophers; ++i) {
    threads[i] = std::thread(philosopher, i);
  }
  for (auto &t : threads) {
    t.join();
  }
  std::cout << "所有线程已退出。\n";
}
