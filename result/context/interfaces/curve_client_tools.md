# curve_client_tools.hpp 接口摘要

## Struct

- `curve_client_tools_t`

## 自由函数

- `int produce_hello(void *data_,
                              const uint8_t *server_key_,
                              const uint64_t cn_nonce_,
                              const uint8_t *cn_public_,
                              const uint8_t *cn_secret_)`
- `int process_welcome(const uint8_t *msg_data_,
                                size_t msg_size_,
                                const uint8_t *server_key_,
                                const uint8_t *cn_secret_,
                                uint8_t *cn_server_,
                                uint8_t *cn_cookie_,
                                uint8_t *cn_precom_)`
- `int produce_initiate(void *data_,
                                 size_t size_,
                                 const uint64_t cn_nonce_,
                                 const uint8_t *server_key_,
                                 const uint8_t *public_key_,
                                 const uint8_t *secret_key_,
                                 const uint8_t *cn_public_,
                                 const uint8_t *cn_secret_,
                                 const uint8_t *cn_server_,
                                 const uint8_t *cn_cookie_,
                                 const uint8_t *metadata_plaintext_,
                                 const size_t metadata_length_)`
- `bool is_handshake_command_welcome(const uint8_t *msg_data_,
                                              const size_t msg_size_)`
- `bool is_handshake_command_ready(const uint8_t *msg_data_,
                                            const size_t msg_size_)`
- `bool is_handshake_command_error(const uint8_t *msg_data_,
                                            const size_t msg_size_)`
- `c urve_client_tools_t(const uint8_t (&curve_public_key_)[crypto_box_PUBLICKEYBYTES],
      const uint8_t (&curve_secret_key_)[crypto_box_SECRETKEYBYTES],
      const uint8_t (&curve_server_key_)[crypto_box_PUBLICKEYBYTES])`
- `int produce_hello(void *data_, const uint64_t cn_nonce_)`
- `int process_welcome(const uint8_t *msg_data_,
                         size_t msg_size_,
                         uint8_t *cn_precom_)`
- `int produce_initiate(void *data_,
                          size_t size_,
                          const uint64_t cn_nonce_,
                          const uint8_t *metadata_plaintext_,
                          const size_t metadata_length_)`
- `private:
    template <size_t N>
    static bool is_handshake_command(const uint8_t *msg_data_,
                                      const size_t msg_size_,
                                      const char (&prefix_)[N])`

## 依赖

- `wire.hpp`
- `err.hpp`
- `secure_allocator.hpp`
