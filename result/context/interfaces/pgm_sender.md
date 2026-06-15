# pgm_sender.hpp 接口摘要

## 类

### class io_thread_t

### class session_base_t

### class pgm_sender_t

## 自由函数

- `int init(bool udp_encapsulation_, const char *network_)`
- `bool has_handshake_stage()`
- `void plug(zmq::io_thread_t *io_thread_, zmq::session_base_t *session_)`
- `void terminate()`
- `bool restart_input()`
- `void restart_output()`
- `void zap_msg_available()`
- `const endpoint_uri_pair_t & get_endpoint()`
- `void in_event()`
- `void out_event()`
- `void timer_event(int token)`
- `private:
    
    void unplug()`

## 依赖

- `stdint.hpp`
- `io_object.hpp`
- `i_engine.hpp`
- `options.hpp`
- `pgm_socket.hpp`
- `v1_encoder.hpp`
- `msg.hpp`
