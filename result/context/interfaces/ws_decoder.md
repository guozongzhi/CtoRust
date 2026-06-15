# ws_decoder.hpp 接口摘要

## 类

### class ws_decoder_t

## 自由函数

- `msg_t * msg()`
- `private:
    int opcode_ready(unsigned char const *)`
- `int size_first_byte_ready(unsigned char const *)`
- `int short_size_ready(unsigned char const *)`
- `int long_size_ready(unsigned char const *)`
- `int mask_ready(unsigned char const *)`
- `int flags_ready(unsigned char const *)`
- `int message_ready(unsigned char const *)`
- `int size_ready(unsigned char const *)`

## 依赖

- `decoder.hpp`
- `decoder_allocators.hpp`
- `ws_protocol.hpp`
