# plain_server.hpp 接口摘要

## 类

### class msg_t

### class session_base_t

### class plain_server_t

## 自由函数

- `int next_handshake_command(msg_t *msg_)`
- `int process_handshake_command(msg_t *msg_)`
- `private:
    static void produce_welcome(msg_t *msg_)`
- `void produce_ready(msg_t *msg_)`
- `void produce_error(msg_t *msg_)`
- `int process_hello(msg_t *msg_)`
- `int process_initiate(msg_t *msg_)`
- `void send_zap_request(const std::string &username_,
                           const std::string &password_)`

## 依赖

- `options.hpp`
- `zap_client.hpp`
