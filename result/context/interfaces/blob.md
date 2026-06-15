# blob.hpp 接口摘要

## Struct

- `reference_tag_t`
- `blob_t`

## 自由函数

- `std::pair<const K, V> make_pair_fix_const(const K &k, const V &v)`
- `_ owned(true)`
- `size_t size()`
- `const unsigned char * data()`
- `m emcmp(_data, other_._data, std::min (_size, other_._size))`
- `void set_deep_copy(blob_t const &other_)`
- `void set(const unsigned char *const data_, const size_t size_)`
- `void clear()`
- `_ owned(other_._owned)`
- `i f(this != &other_)`

## 依赖

- `macros.hpp`
- `err.hpp`
