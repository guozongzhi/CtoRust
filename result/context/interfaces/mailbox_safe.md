# mailbox_safe.hpp 接口摘要

## 类

### class mailbox_safe_t

## 自由函数

- `void send(const command_t &cmd_)`
- `int recv(command_t *cmd_, int timeout_)`
- `void add_signaler(signaler_t *signaler_)`
- `void remove_signaler(signaler_t *signaler_)`
- `void clear_signalers()`

## 依赖

- `signaler.hpp`
- `fd.hpp`
- `config.hpp`
- `command.hpp`
- `ypipe.hpp`
- `mutex.hpp`
- `i_mailbox.hpp`
- `condition_variable.hpp`
