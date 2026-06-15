# server.hpp 接口摘要

## 类

### class ctx_t

### class msg_t

### class pipe_t

### class server_t : public socket_base_t

## Struct

- `outpipe_t`

## 自由函数

- `void xattach_pipe(zmq::pipe_t *pipe_,
                       bool subscribe_to_all_,
                       bool locally_initiated_)`
- `int xsend(zmq::msg_t *msg_)`
- `int xrecv(zmq::msg_t *msg_)`
- `bool xhas_in()`
- `bool xhas_out()`
- `void xread_activated(zmq::pipe_t *pipe_)`
- `void xwrite_activated(zmq::pipe_t *pipe_)`
- `void xpipe_terminated(zmq::pipe_t *pipe_)`

## 依赖

- `socket_base.hpp`
- `session_base.hpp`
- `stdint.hpp`
- `blob.hpp`
- `fq.hpp`
