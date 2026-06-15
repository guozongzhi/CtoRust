# ws_connecter.hpp 接口摘要

## 类

### class ws_connecter_t

## 自由函数

- `protected:
    void create_engine(fd_t fd, const std::string &local_address_)`
- `void process_term(int linger_)`
- `void out_event()`
- `void timer_event(int id_)`
- `void start_connecting()`
- `void add_connect_timer()`
- `int open()`
- `fd_t connect()`
- `bool tune_socket(fd_t fd_)`

## 依赖

- `fd.hpp`
- `stdint.hpp`
- `stream_connecter_base.hpp`
