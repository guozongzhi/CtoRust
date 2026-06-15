# decoder.hpp 接口摘要

## 类

### class decoder_base_t : public i_decoder

## 自由函数

- `i f(_to_read >= _allocator.size ())`
- `i f(data_ == _read_pos)`
- `w hile(bytes_used_ < size_)`
- `void next_step(void *read_pos_, std::size_t to_read_, step_t next_)`
- `A & get_allocator()`

## 依赖

- `decoder_allocators.hpp`
- `err.hpp`
- `i_decoder.hpp`
- `stdint.hpp`
