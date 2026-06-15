# xsub.hpp 接口摘要

## 类

### class ctx_t

### class pipe_t

### class io_thread_t

### class xsub_t : public socket_base_t

## 自由函数

- `private:
    
    bool match(zmq::msg_t *msg_)`
- `void send_subscription(unsigned char *data_, size_t size_, void *arg_)`

## 依赖

- `socket_base.hpp`
- `session_base.hpp`
- `dist.hpp`
- `fq.hpp`
- `radix_tree.hpp`
- `trie.hpp`
