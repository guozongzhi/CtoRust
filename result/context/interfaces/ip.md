# ip.hpp 接口摘要

## 自由函数

- `fd_t open_socket(int domain_, int type_, int protocol_)`
- `void unblock_socket(fd_t s_)`
- `void enable_ipv4_mapping(fd_t s_)`
- `int get_peer_ip_address(fd_t sockfd_, std::string &ip_addr_)`
- `void set_ip_type_of_service(fd_t s_, int iptos_)`
- `void set_socket_priority(fd_t s_, int priority_)`
- `int set_nosigpipe(fd_t s_)`
- `int bind_to_device(fd_t s_, const std::string &bound_device_)`
- `bool initialize_network()`
- `void shutdown_network()`
- `int make_fdpair(fd_t *r_, fd_t *w_)`
- `void make_socket_noninheritable(fd_t sock_)`
- `void assert_success_or_recoverable(fd_t s_, int rc_)`
- `int create_ipc_wildcard_address(std::string &path_, std::string &file_)`

## 依赖

- `fd.hpp`
