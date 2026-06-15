# udp_address.hpp 接口摘要

## 类

### class udp_address_t

## 自由函数

- `int resolve(const char *name_, bool bind_, bool ipv6_)`
- `int to_string(std::string &addr_)`
- `int family()`
- `bool is_mcast()`
- `const ip_addr_t * bind_addr()`
- `int bind_if()`
- `const ip_addr_t * target_addr()`

## 依赖

- `ip_resolver.hpp`
