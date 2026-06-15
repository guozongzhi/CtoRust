# reaper.hpp 接口摘要

## 类

### class ctx_t

### class socket_base_t

### class reaper_t

## 自由函数

- `mailbox_t * get_mailbox()`
- `void start()`
- `void stop()`
- `void in_event()`
- `void out_event()`
- `void timer_event(int id_)`
- `private:
    
    void process_stop()`
- `void process_reap(zmq::socket_base_t *socket_)`
- `void process_reaped()`

## 依赖

- `object.hpp`
- `mailbox.hpp`
- `poller.hpp`
- `i_poll_events.hpp`
