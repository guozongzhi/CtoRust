# compat.hpp 接口摘要

## 自由函数

- `size_t strlcpy(char *dest_, const char *src_, const size_t dest_size_)`
- `int strcpy_s(char (&dest_)[size], const char *const src_)`
- `size_t strnlen(const char *s, size_t len)`

## 依赖

- `precompiled.hpp`
