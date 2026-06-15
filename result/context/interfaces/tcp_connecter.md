# tcp_connecter.hpp 接口摘要

## 类

### class tcp_connecter_t

## 自由函数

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
