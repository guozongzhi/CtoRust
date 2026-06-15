# object.hpp 接口摘要

## 类

### class ctx_t

### class pipe_t

### class socket_base_t

### class session_base_t

### class io_thread_t

### class own_t

### class object_t

## Struct

- `i_engine`
- `endpoint_t`
- `pending_connection_t`
- `command_t`

## 自由函数

- `o bject_t(object_t *parent_)`
- `uint32_t get_tid()`
- `void set_tid(uint32_t id_)`
- `ctx_t * get_ctx()`
- `void process_command(const zmq::command_t &cmd_)`
- `void send_inproc_connected(zmq::socket_base_t *socket_)`
- `void send_bind(zmq::own_t *destination_,
                    zmq::pipe_t *pipe_,
                    bool inc_seqnum_ = true)`
- `protected:
    
    
    int register_endpoint(const char *addr_, const zmq::endpoint_t &endpoint_)`
- `int unregister_endpoint(const std::string &addr_, socket_base_t *socket_)`
- `void unregister_endpoints(zmq::socket_base_t *socket_)`
- `zmq::endpoint_t find_endpoint(const char *addr_)`
- `void pend_connection(const std::string &addr_,
                          const endpoint_t &endpoint_,
                          pipe_t **pipes_)`
- `void connect_pending(const char *addr_, zmq::socket_base_t *bind_socket_)`
- `void destroy_socket(zmq::socket_base_t *socket_)`
- `void log(const char *format_, ...)`
- `zmq::io_thread_t * choose_io_thread(uint64_t affinity_)`
- `void send_stop()`
- `void send_plug(zmq::own_t *destination_, bool inc_seqnum_ = true)`
- `void send_own(zmq::own_t *destination_, zmq::own_t *object_)`
- `void send_attach(zmq::session_base_t *destination_,
                      zmq::i_engine *engine_,
                      bool inc_seqnum_ = true)`
- `void send_activate_read(zmq::pipe_t *destination_)`
- `void send_activate_write(zmq::pipe_t *destination_, uint64_t msgs_read_)`
- `void send_hiccup(zmq::pipe_t *destination_, void *pipe_)`
- `void send_pipe_peer_stats(zmq::pipe_t *destination_,
                               uint64_t queue_count_,
                               zmq::own_t *socket_base,
                               endpoint_uri_pair_t *endpoint_pair_)`
- `void send_pipe_stats_publish(zmq::own_t *destination_,
                                  uint64_t outbound_queue_count_,
                                  uint64_t inbound_queue_count_,
                                  endpoint_uri_pair_t *endpoint_pair_)`
- `void send_pipe_term(zmq::pipe_t *destination_)`
- `void send_pipe_term_ack(zmq::pipe_t *destination_)`
- `void send_pipe_hwm(zmq::pipe_t *destination_, int inhwm_, int outhwm_)`
- `void send_term_req(zmq::own_t *destination_, zmq::own_t *object_)`
- `void send_term(zmq::own_t *destination_, int linger_)`
- `void send_term_ack(zmq::own_t *destination_)`
- `void send_term_endpoint(own_t *destination_, std::string *endpoint_)`
- `void send_reap(zmq::socket_base_t *socket_)`
- `void send_reaped()`
- `void send_done()`
- `void send_conn_failed(zmq::session_base_t *destination_)`
- `void process_stop()`
- `void process_plug()`
- `void process_own(zmq::own_t *object_)`
- `void process_attach(zmq::i_engine *engine_)`
- `void process_bind(zmq::pipe_t *pipe_)`
- `void process_activate_read()`
- `void process_activate_write(uint64_t msgs_read_)`
- `void process_hiccup(void *pipe_)`
- `void process_pipe_peer_stats(uint64_t queue_count_,
                                          zmq::own_t *socket_base_,
                                          endpoint_uri_pair_t *endpoint_pair_)`
- `void process_pipe_stats_publish(uint64_t outbound_queue_count_,
                                uint64_t inbound_queue_count_,
                                endpoint_uri_pair_t *endpoint_pair_)`
- `void process_pipe_term()`
- `void process_pipe_term_ack()`
- `void process_pipe_hwm(int inhwm_, int outhwm_)`
- `void process_term_req(zmq::own_t *object_)`
- `void process_term(int linger_)`
- `void process_term_ack()`
- `void process_term_endpoint(std::string *endpoint_)`
- `void process_reap(zmq::socket_base_t *socket_)`
- `void process_reaped()`
- `void process_conn_failed()`
- `void process_seqnum()`
- `void send_command(const command_t &cmd_)`

## 依赖

- `endpoint.hpp`
- `macros.hpp`
- `stdint.hpp`
