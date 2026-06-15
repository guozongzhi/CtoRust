# timers.hpp 接口摘要

## 类

### class timers_t

## Struct

- `match_by_id`

## 自由函数

- `int add(size_t interval_, timers_timer_fn handler_, void *arg_)`
- `int set_interval(int timer_id_, size_t interval_)`
- `int reset(int timer_id_)`
- `int cancel(int timer_id_)`
- `long timeout()`
- `int execute()`
- `bool check_tag()`

## 依赖

- `clock.hpp`
