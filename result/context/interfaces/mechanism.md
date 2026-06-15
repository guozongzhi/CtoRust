# mechanism.hpp 接口摘要

## 类

### class msg_t

### class session_base_t

### class mechanism_t

## Enum

- `status_t`

## 自由函数

- `m echanism_t(const options_t &options_)`
- `int next_handshake_command(msg_t *msg_)`
- `int process_handshake_command(msg_t *msg_)`
- `int encode(msg_t *)`
- `int decode(msg_t *)`
- `int zap_msg_available()`
- `status_t status()`
- `void set_peer_routing_id(const void *id_ptr_, size_t id_size_)`
- `void peer_routing_id(msg_t *msg_)`
- `void set_user_id(const void *user_id_, size_t size_)`
- `const blob_t & get_user_id()`
- `const metadata_t::dict_t & get_zmtp_properties()`
- `const metadata_t::dict_t & get_zap_properties()`
- `protected:
    
    
    static const char * socket_type_string(int socket_type_)`
- `size_t add_property(unsigned char *ptr_,
                                size_t ptr_capacity_,
                                const char *name_,
                                const void *value_,
                                size_t value_len_)`
- `size_t property_len(const char *name_, size_t value_len_)`
- `size_t add_basic_properties(unsigned char *ptr_,
                                 size_t ptr_capacity_)`
- `size_t basic_properties_len()`
- `void make_command_with_basic_properties(msg_t *msg_,
                                             const char *prefix_,
                                             size_t prefix_len_)`
- `int parse_metadata(const unsigned char *ptr_,
                        size_t length_,
                        bool zap_flag_ = false)`
- `int property(const std::string &name_, const void *value_, size_t length_)`
- `bool check_socket_type(const char *type_, size_t len_)`

## 依赖

- `stdint.hpp`
- `options.hpp`
- `blob.hpp`
- `metadata.hpp`
