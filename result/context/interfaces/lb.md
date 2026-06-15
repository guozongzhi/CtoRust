# lb.hpp 接口摘要

## 类

### class msg_t

### class pipe_t

### class lb_t

## 自由函数

- `void attach(pipe_t *pipe_)`
- `void activated(pipe_t *pipe_)`
- `void pipe_terminated(pipe_t *pipe_)`
- `int send(msg_t *msg_)`
- `int sendpipe(msg_t *msg_, pipe_t **pipe_)`
- `bool has_out()`

## 依赖

- `array.hpp`
