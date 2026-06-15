# vmci_address.hpp 接口摘要

## 类

### class vmci_address_t

## Struct

- `sockaddr_vm`

## 自由函数

- `v mci_address_t(ctx_t *parent_)`
- `v mci_address_t(const sockaddr *sa, socklen_t sa_len, ctx_t *parent_)`
- `int resolve(const char *path_)`
- `int to_string(std::string &addr_)`
- `unsigned short family()`
- `const sockaddr * addr()`
- `socklen_t addrlen()`

## 依赖

- `ctx.hpp`
