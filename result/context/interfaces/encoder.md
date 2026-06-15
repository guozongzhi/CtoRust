# encoder.hpp 接口摘要

## 类

### class encoder_base_t : public i_encoder

## 自由函数

- `_ in_progress(NULL)`
- `w hile(pos < buffersize)`
- `z mq_assert(in_progress () == NULL)`
- `void next_step(void *write_pos_,
                    size_t to_write_,
                    step_t next_,
                    bool new_msg_flag_)`
- `msg_t * in_progress()`

## 依赖

- `err.hpp`
- `i_encoder.hpp`
- `msg.hpp`
