# stream_listener_base.hpp 接口摘要

## 类

### class io_thread_t

### class socket_base_t

### class stream_listener_base_t : public own_t

## 自由函数

- `int get_local_address(std::string &addr_)`
- `protected:
    virtual std::string get_socket_name(fd_t fd_,
                                         socket_end_t socket_end_)`
- `protected:
    
    virtual int close()`
- `void create_engine(fd_t fd)`

## 依赖

- `fd.hpp`
- `own.hpp`
- `stdint.hpp`
- `io_object.hpp`
- `address.hpp`
