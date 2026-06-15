# gssapi_server.hpp 接口摘要

## 类

### class msg_t

### class session_base_t

### class gssapi_server_t

## Enum

- `state_t`

## 自由函数

- `void accept_context()`
- `int produce_next_token(msg_t *msg_)`
- `int process_next_token(msg_t *msg_)`
- `void send_zap_request()`

## 依赖

- `gssapi_mechanism_base.hpp`
- `zap_client.hpp`
