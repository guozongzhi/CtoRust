# polling_util.hpp 接口摘要

## 类

### class fast_vector_t

### class resizable_fast_vector_t

### class optimized_fd_set_t

### class resizable_optimized_fd_set_t

### class optimized_fd_set_t

### class resizable_optimized_fd_set_t : public optimized_fd_set_t

## 自由函数

- `void resize(const size_t nitems_)`
- `T * get_buf()`
- `timeout_t compute_timeout(bool first_pass_, long timeout_, uint64_t now_, uint64_t end_)`
- `size_t valid_pollset_bytes(const fd_set &pollset_)`
- `size_t valid_pollset_bytes(const fd_set &)`
- `fd_set * get()`
- `public:
    void resize(size_t nevents_)`
- `void resize(size_t)`

## 依赖

- `macros.hpp`
- `stdint.hpp`
- `err.hpp`
