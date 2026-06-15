# tcp_address.hpp 接口摘要

## 类

### class tcp_address_t

### class tcp_address_mask_t

## 自由函数

- `t cp_address_t(const sockaddr *sa_, socklen_t sa_len_)`
- `int resolve(const char *name_, bool local_, bool ipv6_)`
- `int to_string(std::string &addr_)`
- `unsigned short family()`
- `const sockaddr * addr()`
- `socklen_t addrlen()`
- `const sockaddr * src_addr()`
- `socklen_t src_addrlen()`
- `bool has_src_addr()`
- `int resolve(const char *name_, bool ipv6_)`
- `bool match_address(const struct sockaddr *ss_, socklen_t ss_len_)`

## 依赖

- `ip_resolver.hpp`
