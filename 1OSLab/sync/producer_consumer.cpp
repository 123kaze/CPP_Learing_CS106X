#include "pv.h"
#include <cstdio>
#include <iostream>
#include <queue>
#include <thread>

constexpr int kCapacity = 3;
constexpr int kItems = 10;
std::queue<int> buffer; // queue 不限制容量，由你的同步代码保证上限。

// TODO: 声明需要的信号量，并填写初值。
Semaphore empty = kCapacity;
Semaphore full = 0;
// 记住需要加锁!!不许并发访问buffer
Semaphore mutex = 1;

void producer() {
  for (int i = 0; i < kItems; ++i) {
    // TODO: 把 i 放入缓冲区（包括同步）。
    P(empty);
    // 生产者拿到空位后，放入元素；放完以后要 V(full)，
    // 通知消费者多了一个元素。不能先 V(full) 再 P(full)。
    P(mutex);
    buffer.push(i);
    V(mutex);
    V(full);
  }
}

void consumer() {
  for (int i = 0; i < kItems; ++i) {
    // TODO: 从缓冲区取出一个数并打印（包括同步）。
    P(full);
    P(mutex);
    int num = buffer.front();
    buffer.pop();
    V(mutex);
    V(empty);
    std::cout << num << std::endl;
  }
}

int main() {
  std::cout << "缓冲区容量上限：" << kCapacity << '\n';
  std::thread p(producer), c(consumer);
  p.join();
  c.join();
  std::cout << "所有线程已退出。\n";
}
