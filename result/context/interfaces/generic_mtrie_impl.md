# generic_mtrie_impl.hpp 接口摘要

## 自由函数

- `bool generic_mtrie_t<T>:: add(prefix_t prefix_, size_t size_, value_t *pipe_)`
- `template <typename Arg>
void generic_mtrie_t<T>:: rm(value_t *pipe_,
                             void (*func_) (prefix_t data_,
                                            size_t size_,
                                            Arg arg_),
                             Arg arg_,
                             bool call_on_uniq_)`
- `typename generic_mtrie_t<T>::rm_result
generic_mtrie_t<T>:: rm(prefix_t prefix_, size_t size_, value_t *pipe_)`
- `template <typename Arg>
void generic_mtrie_t<T>:: match(prefix_t data_,
                                size_t size_,
                                void (*func_) (value_t *pipe_, Arg arg_),
                                Arg arg_)`
- `bool generic_mtrie_t<T>:: is_redundant()`

## 依赖

- `err.hpp`
- `macros.hpp`
- `generic_mtrie.hpp`
