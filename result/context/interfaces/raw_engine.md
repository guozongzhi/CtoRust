# raw_engine.hpp 接口摘要

## 类

### class io_thread_t

### class session_base_t

### class mechanism_t

### class raw_engine_t

## 自由函数

- `protected:
    void error(error_reason_t reason_)`
- `void plug_internal()`
- `bool handshake()`
- `private:
    int push_raw_msg_to_session(msg_t *msg_)`

## 依赖

- `fd.hpp`
- `i_engine.hpp`
- `io_object.hpp`
- `i_encoder.hpp`
- `i_decoder.hpp`
- `options.hpp`
- `socket_base.hpp`
- `metadata.hpp`
- `msg.hpp`
- `stream_engine_base.hpp`
