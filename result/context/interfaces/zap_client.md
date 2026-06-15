# zap_client.hpp 接口摘要

## 类

### class zap_client_t : public virtual

### class zap_client_common_handshake_t : public zap_client_t

## Enum

- `state_t`

## 自由函数

- `void send_zap_request(const char *mechanism_,
                           size_t mechanism_length_,
                           const uint8_t *credentials_,
                           size_t credentials_size_)`
- `void send_zap_request(const char *mechanism_,
                           size_t mechanism_length_,
                           const uint8_t **credentials_,
                           size_t *credentials_sizes_,
                           size_t credentials_count_)`
- `int receive_and_process_zap_reply()`
- `void handle_zap_status_code()`
- `z ap_client_common_handshake_t(session_base_t *session_,
                                   const std::string &peer_address_,
                                   const options_t &options_,
                                   state_t zap_reply_ok_state_)`

## 依赖

- `mechanism_base.hpp`
