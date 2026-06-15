# mechanism_base.hpp 接口摘要

## 类

### class msg_t

### class mechanism_base_t : public mechanism_t

## 自由函数

- `int check_basic_command_structure(msg_t *msg_)`
- `void handle_error_reason(const char *error_reason_,
                              size_t error_reason_len_)`
- `bool zap_required()`

## 依赖

- `mechanism.hpp`
