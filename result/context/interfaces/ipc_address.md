# ipc_address.hpp 接口摘要

## 类

### class ipc_address_t

## Struct

- `sockaddr_un`

## 自由函数

- `i pc_address_t(const sockaddr *sa_, socklen_t sa_len_)`
- `int resolve(const char *path_)`
- `int to_string(std::string &addr_)`
- `const sockaddr * addr()`
- `socklen_t addrlen()`

## 依赖

- `macros.hpp`
