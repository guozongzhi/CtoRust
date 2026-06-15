# ip_resolver.hpp 接口摘要

## 类

### class ip_resolver_options_t

### class ip_resolver_t

## Struct

- `addrinfo`

## 自由函数

- `int family()`
- `bool is_multicast()`
- `uint16_t port()`
- `const struct sockaddr * as_sockaddr()`
- `zmq_socklen_t sockaddr_len()`
- `void set_port(uint16_t)`
- `ip_addr_t any(int family_)`
- `ip_resolver_options_t & bindable(bool bindable_)`
- `ip_resolver_options_t & allow_nic_name(bool allow_)`
- `ip_resolver_options_t & ipv6(bool ipv6_)`
- `ip_resolver_options_t & expect_port(bool expect_)`
- `ip_resolver_options_t & allow_dns(bool allow_)`
- `ip_resolver_options_t & allow_path(bool allow_)`
- `bool bindable()`
- `bool allow_nic_name()`
- `bool ipv6()`
- `bool expect_port()`
- `bool allow_dns()`
- `bool allow_path()`
- `int resolve(ip_addr_t *ip_addr_, const char *name_)`
- `protected:
    
    virtual int do_getaddrinfo(const char *node_,
                                const char *service_,
                                const struct addrinfo *hints_,
                                struct addrinfo **res_)`
- `void do_freeaddrinfo(struct addrinfo *res_)`
- `unsigned int do_if_nametoindex(const char *ifname_)`
- `int resolve_nic_name(ip_addr_t *ip_addr_, const char *nic_)`
- `int resolve_getaddrinfo(ip_addr_t *ip_addr_, const char *addr_)`
- `int get_interface_name(unsigned long index_, char **dest_)`
- `int wchar_to_utf8(const WCHAR *src_, char **dest_)`

## 依赖

- `address.hpp`
