# i_engine.hpp 接口摘要

## 类

### class io_thread_t

### class session_base_t

## Struct

- `i_engine`

## Enum

- `error_reason_t`

## 自由函数

- `bool has_handshake_stage()`
- `void plug(zmq::io_thread_t *io_thread_,
                       class session_base_t *session_)`
- `void terminate()`
- `bool restart_input()`
- `void restart_output()`
- `void zap_msg_available()`
- `const endpoint_uri_pair_t & get_endpoint()`

## 依赖

- `endpoint.hpp`
- `macros.hpp`
