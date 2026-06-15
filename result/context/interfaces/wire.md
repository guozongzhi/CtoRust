# wire.hpp 接口摘要

## 自由函数

- `void put_uint8(unsigned char *buffer_, uint8_t value_)`
- `uint8_t get_uint8(const unsigned char *buffer_)`
- `void put_uint16(unsigned char *buffer_, uint16_t value_)`
- `uint16_t get_uint16(const unsigned char *buffer_)`
- `void put_uint32(unsigned char *buffer_, uint32_t value_)`
- `uint32_t get_uint32(const unsigned char *buffer_)`
- `void put_uint64(unsigned char *buffer_, uint64_t value_)`
- `uint64_t get_uint64(const unsigned char *buffer_)`

## 依赖

- `stdint.hpp`
