# wss_engine.hpp 接口摘要

## 类

### class wss_engine_t : public ws_engine_t

## 自由函数

- `void out_event()`
- `protected:
    bool handshake()`
- `void plug_internal()`
- `int read(void *data, size_t size_)`
- `int write(const void *data_, size_t size_)`
- `private:
    bool do_handshake()`

## 依赖

- `ws_engine.hpp`
