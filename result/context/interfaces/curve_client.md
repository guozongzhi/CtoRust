# curve_client.hpp 接口摘要

## 类

### class msg_t

### class session_base_t

### class curve_client_t

## Enum

- `state_t`

## 自由函数

- `int produce_hello(msg_t *msg_)`
- `int process_welcome(const uint8_t *msg_data_, size_t msg_size_)`
- `int produce_initiate(msg_t *msg_)`
- `int process_ready(const uint8_t *msg_data_, size_t msg_size_)`
- `int process_error(const uint8_t *msg_data_, size_t msg_size_)`

## 依赖

- `curve_mechanism_base.hpp`
- `options.hpp`
- `curve_client_tools.hpp`
