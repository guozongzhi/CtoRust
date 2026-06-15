# gssapi_client.hpp 接口摘要

## 类

### class msg_t

### class session_base_t

### class gssapi_client_t

## Enum

- `state_t`

## 自由函数

- `int initialize_context()`
- `int produce_next_token(msg_t *msg_)`
- `int process_next_token(msg_t *msg_)`

## 依赖

- `gssapi_mechanism_base.hpp`
