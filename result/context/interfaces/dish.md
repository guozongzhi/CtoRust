# dish.hpp 接口摘要

## 类

### class ctx_t

### class pipe_t

### class io_thread_t

### class dish_t

### class dish_session_t

## 自由函数

- `protected:
    
    void xattach_pipe(zmq::pipe_t *pipe_,
                       bool subscribe_to_all_,
                       bool locally_initiated_)`
- `int xsend(zmq::msg_t *msg_)`
- `bool xhas_out()`
- `int xrecv(zmq::msg_t *msg_)`
- `bool xhas_in()`
- `void xread_activated(zmq::pipe_t *pipe_)`
- `void xwrite_activated(zmq::pipe_t *pipe_)`
- `void xhiccuped(pipe_t *pipe_)`
- `void xpipe_terminated(zmq::pipe_t *pipe_)`
- `int xjoin(const char *group_)`
- `int xleave(const char *group_)`
- `private:
    int xxrecv(zmq::msg_t *msg_)`
- `void send_subscriptions(pipe_t *pipe_)`
- `int push_msg(msg_t *msg_)`
- `int pull_msg(msg_t *msg_)`
- `void reset()`

## 依赖

- `socket_base.hpp`
- `session_base.hpp`
- `dist.hpp`
- `fq.hpp`
- `msg.hpp`
