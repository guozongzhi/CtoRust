# stream_connecter_base.hpp 接口摘要

## 类

### class io_thread_t

### class session_base_t

### class stream_connecter_base_t : public own_t

## Struct

- `address_t`

## 自由函数

- `void create_engine(fd_t fd, const std::string &local_address_)`
- `void add_reconnect_timer()`
- `void rm_handle()`
- `void close()`
- `int get_new_reconnect_ivl()`
- `void start_connecting()`

## 依赖

- `fd.hpp`
- `own.hpp`
- `io_object.hpp`
