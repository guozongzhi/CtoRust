# ws_address.hpp 接口摘要

## 类

### class ws_address_t

## 自由函数

- `w s_address_t(const sockaddr *sa_, socklen_t sa_len_)`
- `int resolve(const char *name_, bool local_, bool ipv6_)`
- `int to_string(std::string &addr_)`
- `unsigned short family()`
- `const sockaddr * addr()`
- `socklen_t addrlen()`
- `const char * host()`
- `const char * path()`

## 依赖

- `ip_resolver.hpp`
