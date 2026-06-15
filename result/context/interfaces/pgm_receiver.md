# pgm_receiver.hpp 接口摘要

## 类

### class io_thread_t

### class session_base_t

### class pgm_receiver_t

## Struct

- `peer_info_t`
- `tsi_comp`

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
- `void timer_event(int token)`
- `private:
    
    void unplug()`
- `int process_input(v1_decoder_t *decoder)`
- `void drop_subscriptions()`
- `m emcpy(ll, &ltsi, sizeof (ll))`
- `m emcpy(rl, &rtsi, sizeof (rl))`

## 依赖

- `io_object.hpp`
- `i_engine.hpp`
- `options.hpp`
- `v1_decoder.hpp`
- `pgm_socket.hpp`
