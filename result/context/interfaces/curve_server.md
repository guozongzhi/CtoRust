# curve_server.hpp 接口摘要

## 类

### class curve_server_t

## 自由函数

- `int next_handshake_command(msg_t *msg_)`
- `int process_handshake_command(msg_t *msg_)`
- `int encode(msg_t *msg_)`
- `int decode(msg_t *msg_)`
- `int process_hello(msg_t *msg_)`
- `int produce_welcome(msg_t *msg_)`
- `int process_initiate(msg_t *msg_)`
- `int produce_ready(msg_t *msg_)`
- `int produce_error(msg_t *msg_)`
- `void send_zap_request(const uint8_t *key_)`

## 依赖

- `curve_mechanism_base.hpp`
- `options.hpp`
- `zap_client.hpp`
