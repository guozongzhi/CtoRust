# socks_connecter.hpp 接口摘要

## 类

### class io_thread_t

### class session_base_t

### class socks_connecter_t

## Struct

- `address_t`

## 自由函数

- `void set_auth_method_basic(const std::string &username,
                                const std::string &password)`
- `void set_auth_method_none()`
- `void in_event()`
- `void out_event()`
- `void start_connecting()`
- `int process_server_response(const socks_choice_t &response_)`
- `int process_server_response(const socks_response_t &response_)`
- `int process_server_response(const socks_auth_response_t &response_)`
- `int parse_address(const std::string &address_,
                              std::string &hostname_,
                              uint16_t &port_)`
- `int connect_to_proxy()`
- `void error()`
- `int open()`
- `zmq::fd_t check_proxy_connection()`

## 依赖

- `fd.hpp`
- `stream_connecter_base.hpp`
- `stdint.hpp`
- `socks.hpp`
