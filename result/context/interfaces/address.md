# address.hpp 接口摘要

## 类

### class ctx_t

### class tcp_address_t

### class udp_address_t

### class ws_address_t

### class wss_address_t

### class ipc_address_t

### class tipc_address_t

### class vmci_address_t

## Struct

- `address_t`

## Enum

- `socket_end_t`

## 自由函数

- `a ddress_t(const std::string &protocol_,
               const std::string &address_,
               ctx_t *parent_)`
- `int to_string(std::string &addr_)`
- `zmq_socklen_t get_socket_address(fd_t fd_, socket_end_t socket_end_, sockaddr_storage *ss_)`
- `std::string get_socket_name(fd_t fd_, socket_end_t socket_end_)`

## 依赖

- `fd.hpp`
