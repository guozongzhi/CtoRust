# sub.hpp 接口摘要

## 类

### class ctx_t

### class msg_t

### class io_thread_t

### class socket_base_t

### class sub_t

## 自由函数

- `protected:
    int xsetsockopt(int option_, const void *optval_, size_t optvallen_)`
- `int xsend(zmq::msg_t *msg_)`
- `bool xhas_out()`

## 依赖

- `xsub.hpp`
