# rep.hpp 接口摘要

## 类

### class ctx_t

### class msg_t

### class io_thread_t

### class socket_base_t

### class rep_t

## 自由函数

- `int xsend(zmq::msg_t *msg_)`
- `int xrecv(zmq::msg_t *msg_)`
- `bool xhas_in()`
- `bool xhas_out()`

## 依赖

- `router.hpp`
