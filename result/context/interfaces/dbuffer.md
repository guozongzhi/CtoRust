# dbuffer.hpp 接口摘要

## 类

### class dbuffer_t

### class dbuffer_t

## 自由函数

- `void write(const msg_t &value_)`
- `bool read(msg_t *value_)`
- `bool check_read()`
- `bool probe(bool (*fn_) (const msg_t &))`

## 依赖

- `mutex.hpp`
- `msg.hpp`
