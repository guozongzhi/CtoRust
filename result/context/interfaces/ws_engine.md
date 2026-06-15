# ws_engine.hpp 接口摘要

## 类

### class io_thread_t

### class session_base_t

### class ws_engine_t : public stream_engine_base_t

## 自由函数

- `protected:
    int decode_and_push(msg_t *msg_)`
- `int process_command_message(msg_t *msg_)`
- `int produce_pong_message(msg_t *msg_)`
- `int produce_ping_message(msg_t *msg_)`
- `bool handshake()`
- `void plug_internal()`
- `void start_ws_handshake()`
- `private:
    int routing_id_msg(msg_t *msg_)`
- `int process_routing_id_msg(msg_t *msg_)`
- `int produce_close_message(msg_t *msg_)`
- `int produce_no_msg_after_close(msg_t *msg_)`
- `int close_connection_after_close(msg_t *msg_)`
- `bool select_protocol(const char *protocol)`
- `bool client_handshake()`
- `bool server_handshake()`

## 依赖

- `io_object.hpp`
- `address.hpp`
- `msg.hpp`
- `stream_engine_base.hpp`
- `ws_address.hpp`
