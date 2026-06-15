# xpub.hpp 接口摘要

## 类

### class ctx_t

### class msg_t

### class pipe_t

### class io_thread_t

### class xpub_t : public socket_base_t

## 自由函数

- `private:
    
    
    static void send_unsubscription(zmq::mtrie_t::prefix_t data_,
                                     size_t size_,
                                     xpub_t *self_)`
- `void mark_as_matching(zmq::pipe_t *pipe_, xpub_t *self_)`
- `void mark_last_pipe_as_matching(zmq::pipe_t *pipe_, xpub_t *self_)`

## 依赖

- `socket_base.hpp`
- `session_base.hpp`
- `mtrie.hpp`
- `dist.hpp`
