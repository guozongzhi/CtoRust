# vmci_connecter.hpp 接口摘要

## 类

### class io_thread_t

### class session_base_t

### class vmci_connecter_t

## Struct

- `address_t`

## 自由函数

- `protected:
    std::string get_socket_name(fd_t fd_, socket_end_t socket_end_)`
- `void process_term(int linger_)`
- `void in_event()`
- `void out_event()`
- `void timer_event(int id_)`
- `void start_connecting()`
- `void add_connect_timer()`
- `int get_new_reconnect_ivl()`
- `int open()`
- `fd_t connect()`

## 依赖

- `fd.hpp`
- `own.hpp`
- `stdint.hpp`
- `io_object.hpp`
- `stream_connecter_base.hpp`
