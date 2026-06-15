# ctx.hpp 接口摘要

## 类

### class object_t

### class io_thread_t

### class socket_base_t

### class reaper_t

### class pipe_t

### class thread_ctx_t

### class ctx_t

## Struct

- `endpoint_t`
- `pending_connection_t`

## Enum

- `side`

## 自由函数

- `void start_thread(thread_t &thread_,
                       thread_fn *tfn_,
                       void *arg_,
                       const char *name_ = NULL)`
- `int set(int option_, const void *optval_, size_t optvallen_)`
- `int get(int option_, void *optval_, const size_t *optvallen_)`
- `bool check_tag()`
- `int terminate()`
- `int shutdown()`
- `int get(int option_)`
- `zmq::socket_base_t * create_socket(int type_)`
- `void destroy_socket(zmq::socket_base_t *socket_)`
- `void send_command(uint32_t tid_, const command_t &command_)`
- `zmq::io_thread_t * choose_io_thread(uint64_t affinity_)`
- `zmq::object_t * get_reaper()`
- `int register_endpoint(const char *addr_, const endpoint_t &endpoint_)`
- `int unregister_endpoint(const std::string &addr_,
                             const socket_base_t *socket_)`
- `void unregister_endpoints(const zmq::socket_base_t *socket_)`
- `endpoint_t find_endpoint(const char *addr_)`
- `void pend_connection(const std::string &addr_,
                          const endpoint_t &endpoint_,
                          pipe_t **pipes_)`
- `void connect_pending(const char *addr_, zmq::socket_base_t *bind_socket_)`
- `int get_vmci_socket_family()`
- `bool valid()`
- `private:
    bool start()`
- `void connect_inproc_sockets(zmq::socket_base_t *bind_socket_,
                            const options_t &bind_options_,
                            const pending_connection_t &pending_connection_,
                            side side_)`

## 依赖

- `mailbox.hpp`
- `array.hpp`
- `config.hpp`
- `mutex.hpp`
- `stdint.hpp`
- `options.hpp`
- `atomic_counter.hpp`
- `thread.hpp`
