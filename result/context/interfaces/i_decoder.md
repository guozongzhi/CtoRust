# i_decoder.hpp 接口摘要

## 类

### class msg_t

### class i_decoder

## 自由函数

- `void get_buffer(unsigned char **data_, size_t *size_)`
- `void resize_buffer(size_t)`
- `int decode(const unsigned char *data_, size_t size_, size_t &processed_)`
- `msg_t * msg()`

## 依赖

- `macros.hpp`
- `stdint.hpp`
