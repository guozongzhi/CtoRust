# signaler.hpp 接口摘要

## 类

### class signaler_t

## 自由函数

- `fd_t get_fd()`
- `void send()`
- `int wait(int timeout_)`
- `void recv()`
- `int recv_failable()`
- `bool valid()`
- `void forked()`
- `void close_internal()`

## 依赖

- `fd.hpp`
- `macros.hpp`
