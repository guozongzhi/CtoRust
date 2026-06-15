# generic_mtrie.hpp 接口摘要

## 类

### class generic_mtrie_t

### class generic_mtrie_t

### class generic_mtrie_t

## Struct

- `iter`

## Enum

- `rm_result`

## 自由函数

- `g eneric_mtrie_t()`
- `bool add(prefix_t prefix_, size_t size_, value_t *value_)`
- `void rm(value_t *value_,
             void (*func_) (const unsigned char *data_, size_t size_, Arg arg_),
             Arg arg_,
             bool call_on_uniq_)`
- `rm_result rm(prefix_t prefix_, size_t size_, value_t *value_)`
- `void match(prefix_t data_,
                size_t size_,
                void (*func_) (value_t *value_, Arg arg_),
                Arg arg_)`
- `uint32_t num_prefixes()`
- `private:
    bool is_redundant()`

## 依赖

- `macros.hpp`
- `stdint.hpp`
- `atomic_counter.hpp`
