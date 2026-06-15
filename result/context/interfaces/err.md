# err.hpp 接口摘要

## 自由函数

- `const char * errno_to_string(int errno_)`
- `void zmq_abort(const char *errmsg_)`
- `void print_backtrace()`
- `const char * wsa_error()`
- `const char * wsa_error_no(int no_,
              const char *wsae_wouldblock_string_ = "Operation would block")`
- `void win_error(char *buffer_, size_t buffer_size_)`
- `int wsa_error_to_errno(int errcode_)`
- `i f(errstr != NULL)`
- `i f(unlikely (x))`

## 依赖

- `likely.hpp`
