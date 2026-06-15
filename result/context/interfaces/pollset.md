# pollset.hpp 接口摘要

## 类

### class pollset_t

## Struct

- `i_poll_events`
- `poll_entry_t`

## 自由函数

- `p ollset_t(const thread_ctx_t &ctx_)`
- `handle_t add_fd(fd_t fd_, zmq::i_poll_events *events_)`
- `void rm_fd(handle_t handle_)`
- `void set_pollin(handle_t handle_)`
- `void reset_pollin(handle_t handle_)`
- `void set_pollout(handle_t handle_)`
- `void reset_pollout(handle_t handle_)`
- `void start()`
- `void stop()`
- `int max_fds()`
- `private:
    
    static void worker_routine(void *arg_)`

## 依赖

- `poller.hpp`
- `ctx.hpp`
- `fd.hpp`
- `thread.hpp`
- `poller_base.hpp`
