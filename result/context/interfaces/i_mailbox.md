# i_mailbox.hpp 接口摘要

## 类

### class i_mailbox

## 自由函数

- `void send(const command_t &cmd_)`
- `int recv(command_t *cmd_, int timeout_)`
- `void forked()`

## 依赖

- `macros.hpp`
- `stdint.hpp`
