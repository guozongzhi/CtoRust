# stream.hpp 接口摘要

## 类

### class ctx_t

### class pipe_t

### class stream_t

## 自由函数

- `void xattach_pipe(zmq::pipe_t *pipe_,
                       bool subscribe_to_all_,
                       bool locally_initiated_)`
- `int xsend(zmq::msg_t *msg_)`
- `int xrecv(zmq::msg_t *msg_)`
- `bool xhas_in()`
- `bool xhas_out()`
- `void xread_activated(zmq::pipe_t *pipe_)`
- `void xpipe_terminated(zmq::pipe_t *pipe_)`
- `int xsetsockopt(int option_, const void *optval_, size_t optvallen_)`
- `private:
    
    void identify_peer(pipe_t *pipe_, bool locally_initiated_)`

## 依赖

- `router.hpp`
