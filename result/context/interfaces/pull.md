# pull.hpp 接口摘要

## 类

### class ctx_t

### class pipe_t

### class msg_t

### class io_thread_t

### class pull_t

## 自由函数

- `protected:
    
    void xattach_pipe(zmq::pipe_t *pipe_,
                       bool subscribe_to_all_,
                       bool locally_initiated_)`
- `int xrecv(zmq::msg_t *msg_)`
- `bool xhas_in()`
- `void xread_activated(zmq::pipe_t *pipe_)`
- `void xpipe_terminated(zmq::pipe_t *pipe_)`

## 依赖

- `socket_base.hpp`
- `session_base.hpp`
- `fq.hpp`
