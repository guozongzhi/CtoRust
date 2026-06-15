# curve_mechanism_base.hpp 接口摘要

## 类

### class curve_encoding_t

### class curve_mechanism_base_t : public virtual

## 自由函数

- `int encode(msg_t *msg_)`
- `int decode(msg_t *msg_, int *error_event_code_)`
- `uint8_t * get_writable_precom_buffer()`
- `const uint8_t * get_precom_buffer()`
- `nonce_t get_and_inc_nonce()`
- `void set_peer_nonce(nonce_t peer_nonce_)`
- `private:
    int check_validity(msg_t *msg_, int *error_event_code_)`

## 依赖

- `mechanism_base.hpp`
- `options.hpp`
