# udp_engine.hpp 接口摘要

## 类

### class io_thread_t

### class session_base_t

### class udp_engine_t

## 自由函数

- `int init(address_t *address_, bool send_, bool recv_)`
- `void plug(zmq::io_thread_t *io_thread_, class session_base_t *session_)`
- `void terminate()`
- `bool restart_input()`
- `void restart_output()`
- `void zap_msg_available()`
- `void in_event()`
- `void out_event()`
- `const endpoint_uri_pair_t & get_endpoint()`
- `private:
    int resolve_raw_address(const char *name_, size_t length_)`
- `void sockaddr_to_msg(zmq::msg_t *msg_, const sockaddr_in *addr_)`
- `int set_udp_reuse_address(fd_t s_, bool on_)`
- `int set_udp_reuse_port(fd_t s_, bool on_)`
- `int set_udp_multicast_loop(fd_t s_, bool is_ipv6_, bool loop_)`
- `int set_udp_multicast_ttl(fd_t s_, bool is_ipv6_, int hops_)`
- `int set_udp_multicast_iface(fd_t s_,
                                 bool is_ipv6_,
                                 const udp_address_t *addr_)`
- `int add_membership(fd_t s_, const udp_address_t *addr_)`
- `void error(error_reason_t reason_)`

## 依赖

- `io_object.hpp`
- `i_engine.hpp`
- `address.hpp`
- `msg.hpp`
