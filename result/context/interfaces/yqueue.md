# yqueue.hpp 接口摘要

## 类

### class yqueue_t

### class yqueue_t

## Struct

- `chunk_t`

## 自由函数

- `T & front()`
- `T & back()`
- `void push()`
- `void unpush()`
- `void pop()`
- `chunk_t * allocate_chunk()`

## 依赖

- `err.hpp`
- `atomic_ptr.hpp`
