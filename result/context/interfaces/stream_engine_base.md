# stream_engine_base.hpp 接口摘要

## 类

### class io_thread_t

### class session_base_t

### class mechanism_t

### class stream_engine_base_t : public io_object_t

## 自由函数

- `bool init_properties(properties_t &properties_)`
- `void error(error_reason_t reason_)`
- `int next_handshake_command(msg_t *msg_)`
- `int process_handshake_command(msg_t *msg_)`
- `int pull_msg_from_session(msg_t *msg_)`
- `int push_msg_to_session(msg_t *msg_)`
- `int pull_and_encode(msg_t *msg_)`
- `int decode_and_push(msg_t *msg_)`
- `int push_one_then_decode_and_push(msg_t *msg_)`
- `void set_handshake_timer()`
- `bool handshake()`
- `void plug_internal()`
- `int process_command_message(msg_t *msg_)`
- `int produce_ping_message(msg_t *msg_)`
- `int process_heartbeat_message(msg_t *msg_)`
- `int produce_pong_message(msg_t *msg_)`
- `int read(void *data, size_t size_)`
- `int write(const void *data_, size_t size_)`
- `void reset_pollout()`
- `void set_pollout()`
- `void set_pollin()`
- `session_base_t * session()`
- `socket_base_t * socket()`
- `private:
    bool in_event_internal()`
- `void unplug()`
- `int write_credential(msg_t *msg_)`
- `void mechanism_ready()`

## 依赖

- `fd.hpp`
- `i_engine.hpp`
- `io_object.hpp`
- `i_encoder.hpp`
- `i_decoder.hpp`
- `options.hpp`
- `socket_base.hpp`
- `metadata.hpp`
- `msg.hpp`
- `tcp.hpp`
