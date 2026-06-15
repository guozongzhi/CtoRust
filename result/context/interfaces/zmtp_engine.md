# zmtp_engine.hpp 接口摘要

## 类

### class io_thread_t

### class session_base_t

### class mechanism_t

### class zmtp_engine_t

## 自由函数

- `protected:
    
    bool handshake()`
- `void plug_internal()`
- `int process_command_message(msg_t *msg_)`
- `int produce_ping_message(msg_t *msg_)`
- `int process_heartbeat_message(msg_t *msg_)`
- `int produce_pong_message(msg_t *msg_)`
- `private:
    
    int receive_greeting()`
- `void receive_greeting_versioned()`
- `handshake_fun_t select_handshake_fun(bool unversioned,
                                                 unsigned char revision,
                                                 unsigned char minor)`
- `bool handshake_v1_0_unversioned()`
- `bool handshake_v1_0()`
- `bool handshake_v2_0()`
- `bool handshake_v3_x(bool downgrade_sub)`
- `bool handshake_v3_0()`
- `bool handshake_v3_1()`
- `int routing_id_msg(msg_t *msg_)`
- `int process_routing_id_msg(msg_t *msg_)`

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
- `stream_engine_base.hpp`
