# dealer.hpp 接口摘要

## 类

### class ctx_t

### class msg_t

### class pipe_t

### class io_thread_t

### class socket_base_t

### class dealer_t : public socket_base_t

## 自由函数

- `int sendpipe(zmq::msg_t *msg_, zmq::pipe_t **pipe_)`
- `int recvpipe(zmq::msg_t *msg_, zmq::pipe_t **pipe_)`

## 依赖

- `socket_base.hpp`
- `session_base.hpp`
- `fq.hpp`
- `lb.hpp`
