# v2_decoder.hpp 接口摘要

## 类

### class v2_decoder_t

## 自由函数

- `msg_t * msg()`
- `private:
    int flags_ready(unsigned char const *)`
- `int one_byte_size_ready(unsigned char const *)`
- `int eight_byte_size_ready(unsigned char const *)`
- `int message_ready(unsigned char const *)`
- `int size_ready(uint64_t size_, unsigned char const *)`

## 依赖

- `decoder.hpp`
- `decoder_allocators.hpp`
