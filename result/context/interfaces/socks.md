# socks.hpp 接口摘要

## 类

### class socks_greeting_encoder_t

### class socks_choice_decoder_t

### class socks_basic_auth_request_encoder_t

### class socks_auth_response_decoder_t

### class socks_request_encoder_t

### class socks_response_decoder_t

## Struct

- `socks_greeting_t`
- `socks_choice_t`
- `socks_basic_auth_request_t`
- `socks_auth_response_t`
- `socks_request_t`
- `socks_response_t`

## 自由函数

- `s ocks_greeting_t(uint8_t method_)`
- `s ocks_greeting_t(const uint8_t *methods_, uint8_t num_methods_)`
- `void encode(const socks_greeting_t &greeting_)`
- `int output(fd_t fd_)`
- `bool has_pending_data()`
- `void reset()`
- `s ocks_choice_t(uint8_t method_)`
- `int input(fd_t fd_)`
- `bool message_ready()`
- `socks_choice_t decode()`
- `s ocks_basic_auth_request_t(const std::string &username_,
                                const std::string &password_)`
- `void encode(const socks_basic_auth_request_t &req_)`
- `s ocks_auth_response_t(uint8_t response_code_)`
- `s ocks_request_t(uint8_t command_, std::string hostname_, uint16_t port_)`
- `void encode(const socks_request_t &req_)`
- `s ocks_response_t(uint8_t response_code_,
                      const std::string &address_,
                      uint16_t port_)`

## 依赖

- `fd.hpp`
- `stdint.hpp`
