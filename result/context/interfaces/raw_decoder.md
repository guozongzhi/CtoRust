# raw_decoder.hpp 接口摘要

## 类

### class raw_decoder_t

## 自由函数

- `void get_buffer(unsigned char **data_, size_t *size_)`
- `int decode(const unsigned char *data_, size_t size_, size_t &bytes_used_)`
- `msg_t * msg()`
- `void resize_buffer(size_t)`

## 依赖

- `msg.hpp`
- `i_decoder.hpp`
- `stdint.hpp`
- `decoder_allocators.hpp`
