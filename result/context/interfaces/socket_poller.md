# socket_poller.hpp 接口摘要

## 类

### class socket_poller_t

## 自由函数

- `int add(socket_base_t *socket_, void *user_data_, short events_)`
- `int modify(const socket_base_t *socket_, short events_)`
- `int remove(socket_base_t *socket_)`
- `int add_fd(fd_t fd_, void *user_data_, short events_)`
- `int modify_fd(fd_t fd_, short events_)`
- `int remove_fd(fd_t fd_)`
- `int signaler_fd(fd_t *fd_)`
- `int wait(event_t *events_, int n_events_, long timeout_)`
- `int size()`
- `bool check_tag()`
- `void zero_trail_events(zmq::socket_poller_t::event_t *events_,
                                   int n_events_,
                                   int found_)`
- `int check_events(zmq::socket_poller_t::event_t *events_, int n_events_)`
- `int check_events(zmq::socket_poller_t::event_t *events_,
                      int n_events_,
                      fd_set &inset_,
                      fd_set &outset_,
                      fd_set &errset_)`
- `int adjust_timeout(zmq::clock_t &clock_,
                               long timeout_,
                               uint64_t &now_,
                               uint64_t &end_,
                               bool &first_pass_)`
- `bool is_socket(const item_t &item, const socket_base_t *socket_)`
- `bool is_fd(const item_t &item, fd_t fd_)`
- `int rebuild()`

## 依赖

- `poller.hpp`
- `windows.hpp`
- `socket_base.hpp`
- `signaler.hpp`
- `polling_util.hpp`
