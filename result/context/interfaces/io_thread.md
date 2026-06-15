# io_thread.hpp 接口摘要

## 类

### class ctx_t

### class io_thread_t

## 自由函数

- `void start()`
- `void stop()`
- `mailbox_t * get_mailbox()`
- `void in_event()`
- `void out_event()`
- `void timer_event(int id_)`
- `poller_t * get_poller()`
- `void process_stop()`
- `int get_load()`

## 依赖

- `stdint.hpp`
- `object.hpp`
- `poller.hpp`
- `i_poll_events.hpp`
- `mailbox.hpp`
