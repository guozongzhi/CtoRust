# v1_decoder.hpp 接口摘要

## 类

### class v1_decoder_t

## 自由函数

- `msg_t * msg()`
- `private:
    int one_byte_size_ready(unsigned char const *)`
- `int eight_byte_size_ready(unsigned char const *)`
- `int flags_ready(unsigned char const *)`
- `int message_ready(unsigned char const *)`

## 依赖

- `decoder.hpp`
