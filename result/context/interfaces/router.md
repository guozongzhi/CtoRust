# router.hpp 接口摘要

## 类

### class ctx_t

### class pipe_t

### class router_t : public routing_socket_base_t

## 自由函数

- `protected:
    
    int rollback()`
- `private:
    
    bool identify_peer(pipe_t *pipe_, bool locally_initiated_)`

## 依赖

- `socket_base.hpp`
- `session_base.hpp`
- `stdint.hpp`
- `blob.hpp`
- `msg.hpp`
- `fq.hpp`
