# select.hpp 接口摘要

## 类

### class select_t

## Struct

- `i_poll_events`
- `fds_set_t`
- `fd_entry_t`
- `family_entry_t`
- `timeval`
- `wsa_events_t`

## 自由函数

- `s elect_t(const thread_ctx_t &ctx_)`
- `handle_t add_fd(fd_t fd_, zmq::i_poll_events *events_)`
- `void rm_fd(handle_t handle_)`
- `void set_pollin(handle_t handle_)`
- `void reset_pollin(handle_t handle_)`
- `void set_pollout(handle_t handle_)`
- `void reset_pollout(handle_t handle_)`
- `void stop()`
- `int max_fds()`
- `f ds_set_t()`
- `f ds_set_t(const fds_set_t &other_)`
- `void remove_fd(const fd_t &fd_)`
- `void trigger_events(const fd_entries_t &fd_entries_,
                         const fds_set_t &local_fds_set_,
                         int event_count_)`
- `f amily_entry_t()`
- `void select_family_entry(family_entry_t &family_entry_,
                              int max_fd_,
                              bool use_timeout_,
                              struct timeval &tv_)`
- `w sa_events_t()`
- `int try_retire_fd_entry(family_entries_t::iterator family_entry_it_,
                             zmq::fd_t &handle_)`
- `u_short get_fd_family(fd_t fd_)`
- `u_short determine_fd_family(fd_t fd_)`
- `void cleanup_retired()`
- `bool cleanup_retired(family_entry_t &family_entry_)`
- `bool is_retired_fd(const fd_entry_t &entry_)`
- `fd_entries_t::iterator find_fd_entry_by_handle(fd_entries_t &fd_entries_, handle_t handle_)`

## 依赖

- `poller.hpp`
- `ctx.hpp`
- `fd.hpp`
- `poller_base.hpp`
