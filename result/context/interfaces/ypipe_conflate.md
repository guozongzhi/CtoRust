# ypipe_conflate.hpp 接口摘要

## 类

### class ypipe_conflate_t

## 自由函数

- `void write(const T &value_, bool incomplete_)`
- `bool unwrite(T *)`
- `bool flush()`
- `bool check_read()`
- `bool read(T *value_)`
- `bool probe(bool (*fn_) (const T &))`

## 依赖

- `dbuffer.hpp`
- `ypipe_base.hpp`
