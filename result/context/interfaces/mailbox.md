# mailbox.hpp 接口摘要

## 类

### class mailbox_t

## 自由函数

- `fd_t get_fd()`
- `void send(const command_t &cmd_)`
- `int recv(command_t *cmd_, int timeout_)`
- `bool valid()`

## 依赖

- `signaler.hpp`
- `fd.hpp`
- `config.hpp`
- `command.hpp`
- `ypipe.hpp`
- `mutex.hpp`
- `i_mailbox.hpp`
