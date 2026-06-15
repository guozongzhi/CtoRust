# peer.hpp 接口摘要

## 类

### class ctx_t

### class msg_t

### class pipe_t

### class peer_t

## 自由函数

- `void xattach_pipe(zmq::pipe_t *pipe_,
                       bool subscribe_to_all_,
                       bool locally_initiated_)`
- `uint32_t connect_peer(const char *endpoint_uri_)`

## 依赖

- `socket_base.hpp`
- `server.hpp`
- `session_base.hpp`
- `stdint.hpp`
- `blob.hpp`
- `fq.hpp`
