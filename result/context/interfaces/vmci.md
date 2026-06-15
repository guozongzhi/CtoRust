# vmci.hpp 接口摘要

## Struct

- `timeval`

## 自由函数

- `void tune_vmci_buffer_size(ctx_t *context_,
                            fd_t sockfd_,
                            uint64_t default_size_,
                            uint64_t min_size_,
                            uint64_t max_size_)`
- `void tune_vmci_connect_timeout(ctx_t *context_, fd_t sockfd_, DWORD timeout_)`
- `void tune_vmci_connect_timeout(ctx_t *context_,
                                fd_t sockfd_,
                                struct timeval timeout_)`
- `fd_t vmci_open_socket(const char *address_,
                       const options_t &options_,
                       vmci_address_t *out_vmci_addr_)`

## 依赖

- `fd.hpp`
- `ctx.hpp`
- `windows.hpp`
