# msg.hpp 接口摘要

## 类

### class msg_t

## Struct

- `content_t`
- `long_group_t`

## Enum

- `type_t`
- `group_type_t`

## 自由函数

- `bool check()`
- `int init()`
- `int init(void *data_,
              size_t size_,
              msg_free_fn *ffn_,
              void *hint_,
              content_t *content_ = NULL)`
- `int init_size(size_t size_)`
- `int init_buffer(const void *buf_, size_t size_)`
- `int init_data(void *data_, size_t size_, msg_free_fn *ffn_, void *hint_)`
- `int init_external_storage(content_t *content_,
                               void *data_,
                               size_t size_,
                               msg_free_fn *ffn_,
                               void *hint_)`
- `int init_delimiter()`
- `int init_join()`
- `int init_leave()`
- `int init_subscribe(const size_t size_, const unsigned char *topic)`
- `int init_cancel(const size_t size_, const unsigned char *topic)`
- `int close()`
- `int move(msg_t &src_)`
- `int copy(msg_t &src_)`
- `void * data()`
- `size_t size()`
- `unsigned char flags()`
- `void set_flags(unsigned char flags_)`
- `void reset_flags(unsigned char flags_)`
- `metadata_t * metadata()`
- `void set_metadata(metadata_t *metadata_)`
- `void reset_metadata()`
- `bool is_routing_id()`
- `bool is_credential()`
- `bool is_delimiter()`
- `bool is_join()`
- `bool is_leave()`
- `bool is_ping()`
- `bool is_pong()`
- `bool is_close_cmd()`
- `bool is_subscribe()`
- `bool is_cancel()`
- `size_t command_body_size()`
- `void * command_body()`
- `bool is_vsm()`
- `bool is_cmsg()`
- `bool is_lmsg()`
- `bool is_zcmsg()`
- `uint32_t get_routing_id()`
- `int set_routing_id(uint32_t routing_id_)`
- `int reset_routing_id()`
- `const char * group()`
- `int set_group(const char *group_)`
- `int set_group(const char *, size_t length_)`
- `void add_refs(int refs_)`
- `bool rm_refs(int refs_)`
- `void shrink(size_t new_size_)`
- `private:
    zmq::atomic_counter_t * refcnt()`
- `int close_and_return(zmq::msg_t *msg_, int echo_)`
- `int close_and_return(zmq::msg_t msg_[], int count_, int echo_)`

## 依赖

- `config.hpp`
- `err.hpp`
- `fd.hpp`
- `atomic_counter.hpp`
- `metadata.hpp`
