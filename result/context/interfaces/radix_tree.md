# radix_tree.hpp 接口摘要

## 类

### class radix_tree_t

## Struct

- `node_t`
- `match_result_t`

## 自由函数

- `n ode_t(unsigned char *data_)`
- `uint32_t refcount()`
- `uint32_t prefix_length()`
- `uint32_t edgecount()`
- `unsigned char * prefix()`
- `unsigned char * first_bytes()`
- `unsigned char first_byte_at(size_t index_)`
- `unsigned char * node_pointers()`
- `node_t node_at(size_t index_)`
- `void set_refcount(uint32_t value_)`
- `void set_prefix_length(uint32_t value_)`
- `void set_edgecount(uint32_t value_)`
- `void set_prefix(const unsigned char *bytes_)`
- `void set_first_bytes(const unsigned char *bytes_)`
- `void set_first_byte_at(size_t index_, unsigned char byte_)`
- `void set_node_pointers(const unsigned char *pointers_)`
- `void set_node_at(size_t index_, node_t node_)`
- `void set_edge_at(size_t index_, unsigned char first_byte_, node_t node_)`
- `void resize(size_t prefix_length_, size_t edgecount_)`
- `node_t make_node(size_t refcount_, size_t prefix_length_, size_t edgecount_)`
- `m atch_result_t(size_t key_bytes_matched_,
                    size_t prefix_bytes_matched_,
                    size_t edge_index_,
                    size_t parent_edge_index_,
                    node_t current_,
                    node_t parent_,
                    node_t grandparent)`
- `bool add(const unsigned char *key_, size_t key_size_)`
- `bool rm(const unsigned char *key_, size_t key_size_)`
- `bool check(const unsigned char *key_, size_t key_size_)`
- `void apply(void (*func_) (unsigned char *data, size_t size, void *arg),
                void *arg_)`
- `size_t size()`
- `private:
    match_result_t match(const unsigned char *key_, size_t key_size_, bool is_lookup_)`

## 依赖

- `stdint.hpp`
- `atomic_counter.hpp`
