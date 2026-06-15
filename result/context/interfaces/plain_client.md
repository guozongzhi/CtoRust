# plain_client.hpp 接口摘要

## 类

### class msg_t

### class plain_client_t

## Enum

- `state_t`

## 自由函数

- `int next_handshake_command(msg_t *msg_)`
- `int process_handshake_command(msg_t *msg_)`
- `status_t status()`
- `void produce_hello(msg_t *msg_)`
- `void produce_initiate(msg_t *msg_)`
- `int process_welcome(const unsigned char *cmd_data_, size_t data_size_)`
- `int process_ready(const unsigned char *cmd_data_, size_t data_size_)`
- `int process_error(const unsigned char *cmd_data_, size_t data_size_)`

## 依赖

- `mechanism_base.hpp`
- `options.hpp`
