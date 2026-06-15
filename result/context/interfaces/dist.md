# dist.hpp 接口摘要

## 类

### class pipe_t

### class msg_t

### class dist_t

## 自由函数

- `void attach(zmq::pipe_t *pipe_)`
- `bool has_pipe(zmq::pipe_t *pipe_)`
- `void activated(zmq::pipe_t *pipe_)`
- `void match(zmq::pipe_t *pipe_)`
- `void reverse_match()`
- `void unmatch()`
- `void pipe_terminated(zmq::pipe_t *pipe_)`
- `int send_to_matching(zmq::msg_t *msg_)`
- `int send_to_all(zmq::msg_t *msg_)`
- `bool has_out()`
- `bool check_hwm()`
- `private:
    
    
    bool write(zmq::pipe_t *pipe_, zmq::msg_t *msg_)`
- `void distribute(zmq::msg_t *msg_)`

## 依赖

- `array.hpp`
- `macros.hpp`
