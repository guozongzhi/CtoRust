# req.hpp 接口摘要

## 类

### class ctx_t

### class msg_t

### class io_thread_t

### class socket_base_t

### class req_t

### class req_session_t

## 自由函数

- `int xsend(zmq::msg_t *msg_)`
- `int xrecv(zmq::msg_t *msg_)`
- `bool xhas_in()`
- `bool xhas_out()`
- `int xsetsockopt(int option_, const void *optval_, size_t optvallen_)`
- `void xpipe_terminated(zmq::pipe_t *pipe_)`
- `protected:
    
    
    int recv_reply_pipe(zmq::msg_t *msg_)`
- `int push_msg(msg_t *msg_)`
- `void reset()`

## 依赖

- `dealer.hpp`
- `stdint.hpp`
