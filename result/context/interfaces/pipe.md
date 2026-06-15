# pipe.hpp 接口摘要

## 类

### class pipe_t

### class pipe_t

## Struct

- `i_pipe_events`

## 自由函数

- `int pipepair(zmq::object_t *parents_[2],
              zmq::pipe_t *pipes_[2],
              const int hwms_[2],
              const bool conflate_[2])`
- `void read_activated(zmq::pipe_t *pipe_)`
- `void write_activated(zmq::pipe_t *pipe_)`
- `void hiccuped(zmq::pipe_t *pipe_)`
- `void pipe_terminated(zmq::pipe_t *pipe_)`
- `friend int pipepair(zmq::object_t *parents_[2],
                         zmq::pipe_t *pipes_[2],
                         const int hwms_[2],
                         const bool conflate_[2])`
- `public:
    
    void set_event_sink(i_pipe_events *sink_)`
- `void set_server_socket_routing_id(uint32_t server_socket_routing_id_)`
- `uint32_t get_server_socket_routing_id()`
- `void set_router_socket_routing_id(const blob_t &router_socket_routing_id_)`
- `const blob_t & get_routing_id()`
- `bool check_read()`
- `bool read(msg_t *msg_)`
- `bool check_write()`
- `bool write(const msg_t *msg_)`
- `void rollback()`
- `void flush()`
- `void hiccup()`
- `void set_nodelay()`
- `void terminate(bool delay_)`
- `void set_hwms(int inhwm_, int outhwm_)`
- `void set_hwms_boost(int inhwmboost_, int outhwmboost_)`
- `void send_hwms_to_peer(int inhwm_, int outhwm_)`
- `bool check_hwm()`
- `void set_endpoint_pair(endpoint_uri_pair_t endpoint_pair_)`
- `const endpoint_uri_pair_t & get_endpoint_pair()`
- `void send_stats_to_peer(own_t *socket_base_)`
- `void send_disconnect_msg()`
- `void set_disconnect_msg(const std::vector<unsigned char> &disconnect_)`
- `void send_hiccup_msg(const std::vector<unsigned char> &hiccup_)`
- `void process_delimiter()`
- `p ipe_t(object_t *parent_,
            upipe_t *inpipe_,
            upipe_t *outpipe_,
            int inhwm_,
            int outhwm_,
            bool conflate_)`
- `void set_peer(pipe_t *peer_)`
- `bool is_delimiter(const msg_t &msg_)`
- `int compute_lwm(int hwm_)`
- `void send_routing_id(pipe_t *pipe_, const options_t &options_)`
- `void send_hello_msg(pipe_t *pipe_, const options_t &options_)`

## 依赖

- `ypipe_base.hpp`
- `config.hpp`
- `object.hpp`
- `stdint.hpp`
- `array.hpp`
- `blob.hpp`
- `options.hpp`
- `endpoint.hpp`
- `msg.hpp`
