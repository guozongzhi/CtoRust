# fq.hpp 接口摘要

## 类

### class msg_t

### class pipe_t

### class fq_t

## 自由函数

- `void attach(pipe_t *pipe_)`
- `void activated(pipe_t *pipe_)`
- `void pipe_terminated(pipe_t *pipe_)`
- `int recv(msg_t *msg_)`
- `int recvpipe(msg_t *msg_, pipe_t **pipe_)`
- `bool has_in()`

## 依赖

- `array.hpp`
- `blob.hpp`
