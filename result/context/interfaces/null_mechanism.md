# null_mechanism.hpp 接口摘要

## 类

### class msg_t

### class session_base_t

### class null_mechanism_t

## 自由函数

- `int next_handshake_command(msg_t *msg_)`
- `int process_handshake_command(msg_t *msg_)`
- `int zap_msg_available()`
- `status_t status()`
- `int process_ready_command(const unsigned char *cmd_data_,
                               size_t data_size_)`
- `int process_error_command(const unsigned char *cmd_data_,
                               size_t data_size_)`
- `void send_zap_request()`

## 依赖

- `mechanism.hpp`
- `options.hpp`
- `zap_client.hpp`
