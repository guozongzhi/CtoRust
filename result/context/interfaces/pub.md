# pub.hpp 接口摘要

## 类

### class ctx_t

### class io_thread_t

### class socket_base_t

### class msg_t

### class pub_t

## 自由函数

- `void xattach_pipe(zmq::pipe_t *pipe_,
                       bool subscribe_to_all_ = false,
                       bool locally_initiated_ = false)`
- `int xrecv(zmq::msg_t *msg_)`
- `bool xhas_in()`

## 依赖

- `xpub.hpp`
