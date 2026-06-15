# mutex.hpp 接口摘要

## 类

### class mutex_t

### class mutex_t

### class mutex_t

## Struct

- `scoped_lock_t`
- `scoped_optional_lock_t`

## 自由函数

- `void lock()`
- `bool try_lock()`
- `void unlock()`
- `CRITICAL_SECTION * get_cs()`
- `pthread_mutex_t * get_mutex()`

## 依赖

- `err.hpp`
- `macros.hpp`
- `windows.hpp`
