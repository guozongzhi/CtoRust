# io_object.hpp 接口摘要

## 类

### class io_thread_t

### class io_object_t : public i_poll_events

## 自由函数

- `void plug(zmq::io_thread_t *io_thread_)`
- `void unplug()`
- `handle_t add_fd(fd_t fd_)`
- `void rm_fd(handle_t handle_)`
- `void set_pollin(handle_t handle_)`
- `void reset_pollin(handle_t handle_)`
- `void set_pollout(handle_t handle_)`
- `void reset_pollout(handle_t handle_)`
- `void add_timer(int timeout_, int id_)`
- `void cancel_timer(int id_)`

## 依赖

- `stdint.hpp`
- `poller.hpp`
- `i_poll_events.hpp`
