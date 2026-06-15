# pgm_socket.hpp 接口摘要

## 类

### class pgm_socket_t

## Struct

- `pgm_addrinfo_t`

## 自由函数

- `int init(bool udp_encapsulation_, const char *network_)`
- `int init_address(const char *network_,
                             struct pgm_addrinfo_t **addr,
                             uint16_t *port_number)`
- `void get_receiver_fds(fd_t *receive_fd_, fd_t *waiting_pipe_fd_)`
- `void get_sender_fds(fd_t *send_fd_,
                         fd_t *receive_fd_,
                         fd_t *rdata_notify_fd_,
                         fd_t *pending_notify_fd_)`
- `size_t send(unsigned char *data_, size_t data_len_)`
- `size_t get_max_tsdu_size()`
- `ssize_t receive(void **data_, const pgm_tsi_t **tsi_)`
- `long get_rx_timeout()`
- `long get_tx_timeout()`
- `void process_upstream()`
- `private:
    
    int compute_sqns(int tpdu_)`

## 依赖

- `fd.hpp`
- `options.hpp`
