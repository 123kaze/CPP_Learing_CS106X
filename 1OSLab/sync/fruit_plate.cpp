#include "pv.h"
#include <iostream>
#include <thread>

constexpr int kRounds = 3;

enum Fruit { Empty, Apple, Orange };
Fruit plate = Empty;
Semaphore fullApple = 0;
Semaphore fullOrange = 0;
Semaphore empty = 1;
// TODO: 声明需要的信号量，并填写初值。

void father() {
  for (int i = 0; i < kRounds; ++i) {
    // TODO: 放一个苹果（包括同步）。
    P(empty);
    V(fullApple);
  }
}

void mother() {
  for (int i = 0; i < kRounds; ++i) {
    // TODO: 放一个橘子（包括同步）。
    P(empty);
    V(fullOrange);
  }
}

void daughter() {
  for (int i = 0; i < kRounds; ++i) {
    // TODO: 取一个苹果（包括同步）。
    P(fullApple);
    V(empty);
  }
}

void son() {
  for (int i = 0; i < kRounds; ++i) {
    // TODO: 取一个橘子（包括同步）。
    P(fullOrange);
    V(empty);
  }
}

int main() {
  std::thread t1(father), t2(mother), t3(daughter), t4(son);
  t1.join();
  t2.join();
  t3.join();
  t4.join();
  std::cout << "所有线程已退出。\n";
}
