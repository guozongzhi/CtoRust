# ipc_listener.hpp 接口摘要

## 类

### class ipc_listener_t

## 自由函数

- `int set_local_address(const char *addr_)`
- `protected:
    std::string get_socket_name(fd_t fd_, socket_end_t socket_end_)`
- `private:
    
    void in_event()`
- `bool filter(fd_t sock_)`
- `int close()`
- `fd_t accept()`

## 依赖

- `fd.hpp`
- `stream_listener_base.hpp`
