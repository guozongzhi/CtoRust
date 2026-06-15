# tipc_address.hpp 接口摘要

## 类

### class tipc_address_t

## Struct

- `sockaddr_tipc`

## 自由函数

- `t ipc_address_t(const sockaddr *sa, socklen_t sa_len)`
- `int resolve(const char *name)`
- `int to_string(std::string &addr_)`
- `bool is_service()`
- `bool is_random()`
- `void set_random()`
- `const sockaddr * addr()`
- `socklen_t addrlen()`
