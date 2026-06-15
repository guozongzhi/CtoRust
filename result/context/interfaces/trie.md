# trie.hpp 接口摘要

## 类

### class trie_t

### class trie_t

### class trie_t

### class trie_with_size_t

## 自由函数

- `bool add(unsigned char *prefix_, size_t size_)`
- `bool rm(unsigned char *prefix_, size_t size_)`
- `bool check(const unsigned char *data_, size_t size_)`
- `void apply(void (*func_) (unsigned char *data_, size_t size_, void *arg_),
                void *arg_)`
- `private:
    void apply_helper(unsigned char **buff_,
                       size_t buffsize_,
                       size_t maxbuffsize_,
                       void (*func_) (unsigned char *data_,
                                      size_t size_,
                                      void *arg_),
                       void *arg_)`
- `bool is_redundant()`
- `uint32_t num_prefixes()`

## 依赖

- `macros.hpp`
- `stdint.hpp`
- `atomic_counter.hpp`
