# ws_listener.hpp 接口摘要

## 类

### class ws_listener_t

## 自由函数

- `int set_local_address(const char *addr_)`
- `protected:
    std::string get_socket_name(fd_t fd_, socket_end_t socket_end_)`
- `void create_engine(fd_t fd)`
- `private:
    
    void in_event()`
- `fd_t accept()`
- `int create_socket(const char *addr_)`

## 依赖

- `fd.hpp`
- `ws_address.hpp`
- `stream_listener_base.hpp`
