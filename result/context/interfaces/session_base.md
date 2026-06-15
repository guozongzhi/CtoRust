# session_base.hpp 接口摘要

## 类

### class io_thread_t

### class session_base_t : public own_t

### class hello_msg_session_t

## Struct

- `i_engine`
- `address_t`

## 自由函数

- `public:
    
    static session_base_t * create(zmq::io_thread_t *io_thread_,
                                   bool active_,
                                   zmq::socket_base_t *socket_,
                                   const options_t &options_,
                                   address_t *addr_)`
- `void attach_pipe(zmq::pipe_t *pipe_)`
- `void reset()`
- `void flush()`
- `void rollback()`
- `void engine_error(bool handshaked_, zmq::i_engine::error_reason_t reason_)`
- `void engine_ready()`
- `int push_msg(msg_t *msg_)`
- `int zap_connect()`
- `bool zap_enabled()`
- `int pull_msg(msg_t *msg_)`
- `int read_zap_msg(msg_t *msg_)`
- `int write_zap_msg(msg_t *msg_)`
- `socket_base_t * get_socket()`
- `const endpoint_uri_pair_t & get_endpoint()`
- `private:
    void start_connecting(bool wait_)`
- `void reconnect()`
- `void clean_pipes()`

## 依赖

- `own.hpp`
- `io_object.hpp`
- `pipe.hpp`
- `socket_base.hpp`
- `i_engine.hpp`
- `msg.hpp`
