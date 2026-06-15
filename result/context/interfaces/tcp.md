# tcp.hpp 接口摘要

## 类

### class tcp_address_t

## Struct

- `options_t`

## 自由函数

- `int tune_tcp_socket(fd_t s_)`
- `int set_tcp_send_buffer(fd_t sockfd_, int bufsize_)`
- `int set_tcp_receive_buffer(fd_t sockfd_, int bufsize_)`
- `int tune_tcp_keepalives(fd_t s_,
                         int keepalive_,
                         int keepalive_cnt_,
                         int keepalive_idle_,
                         int keepalive_intvl_)`
- `int tune_tcp_maxrt(fd_t sockfd_, int timeout_)`
- `int tcp_write(fd_t s_, const void *data_, size_t size_)`
- `int tcp_read(fd_t s_, void *data_, size_t size_)`
- `void tcp_tune_loopback_fast_path(fd_t socket_)`
- `void tune_tcp_busy_poll(fd_t socket_, int busy_poll_)`
- `fd_t tcp_open_socket(const char *address_,
                      const options_t &options_,
                      bool local_,
                      bool fallback_to_ipv4_,
                      tcp_address_t *out_tcp_addr_)`

## 依赖

- `fd.hpp`
