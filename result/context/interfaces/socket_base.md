# socket_base.hpp 接口摘要

## 类

### class ctx_t

### class msg_t

### class pipe_t

### class socket_base_t : public own_t

### class inprocs_t

### class routing_socket_base_t : public socket_base_t

## Struct

- `out_pipe_t`

## 自由函数

- `void zmq_free_event(void *data_, void *hint_)`
- `public:
    
    bool check_tag()`
- `bool is_thread_safe()`
- `socket_base_t * create(int type_, zmq::ctx_t *parent_, uint32_t tid_, int sid_)`
- `i_mailbox * get_mailbox()`
- `void stop()`
- `int setsockopt(int option_, const void *optval_, size_t optvallen_)`
- `int getsockopt(int option_, void *optval_, size_t *optvallen_)`
- `int bind(const char *endpoint_uri_)`
- `int connect(const char *endpoint_uri_)`
- `int term_endpoint(const char *endpoint_uri_)`
- `int send(zmq::msg_t *msg_, int flags_)`
- `int recv(zmq::msg_t *msg_, int flags_)`
- `void add_signaler(signaler_t *s_)`
- `void remove_signaler(signaler_t *s_)`
- `int close()`
- `bool has_in()`
- `bool has_out()`
- `int join(const char *group_)`
- `int leave(const char *group_)`
- `void start_reaping(poller_t *poller_)`
- `void lock()`
- `void unlock()`
- `int monitor(const char *endpoint_,
                 uint64_t events_,
                 int event_version_,
                 int type_)`
- `void event_connected(const endpoint_uri_pair_t &endpoint_uri_pair_,
                          zmq::fd_t fd_)`
- `void event_connect_delayed(const endpoint_uri_pair_t &endpoint_uri_pair_,
                                int err_)`
- `void event_connect_retried(const endpoint_uri_pair_t &endpoint_uri_pair_,
                                int interval_)`
- `void event_listening(const endpoint_uri_pair_t &endpoint_uri_pair_,
                          zmq::fd_t fd_)`
- `void event_bind_failed(const endpoint_uri_pair_t &endpoint_uri_pair_,
                            int err_)`
- `void event_accepted(const endpoint_uri_pair_t &endpoint_uri_pair_,
                         zmq::fd_t fd_)`
- `void event_accept_failed(const endpoint_uri_pair_t &endpoint_uri_pair_,
                              int err_)`
- `void event_closed(const endpoint_uri_pair_t &endpoint_uri_pair_,
                       zmq::fd_t fd_)`
- `void event_close_failed(const endpoint_uri_pair_t &endpoint_uri_pair_,
                             int err_)`
- `void event_disconnected(const endpoint_uri_pair_t &endpoint_uri_pair_,
                             zmq::fd_t fd_)`
- `void event_handshake_failed_no_detail(const endpoint_uri_pair_t &endpoint_uri_pair_, int err_)`
- `void event_handshake_failed_protocol(const endpoint_uri_pair_t &endpoint_uri_pair_, int err_)`
- `void event_handshake_failed_auth(const endpoint_uri_pair_t &endpoint_uri_pair_,
                                 int err_)`
- `void event_handshake_succeeded(const endpoint_uri_pair_t &endpoint_uri_pair_,
                               int err_)`
- `int get_peer_state(const void *routing_id_,
                                size_t routing_id_size_)`
- `int query_pipes_stats()`
- `bool is_disconnected()`
- `void xattach_pipe(zmq::pipe_t *pipe_,
                               bool subscribe_to_all_ = false,
                               bool locally_initiated_ = false)`
- `int xsetsockopt(int option_, const void *optval_, size_t optvallen_)`
- `int xgetsockopt(int option_, void *optval_, size_t *optvallen_)`
- `bool xhas_out()`
- `int xsend(zmq::msg_t *msg_)`
- `bool xhas_in()`
- `int xrecv(zmq::msg_t *msg_)`
- `void xread_activated(pipe_t *pipe_)`
- `void xwrite_activated(pipe_t *pipe_)`
- `void xhiccuped(pipe_t *pipe_)`
- `void xpipe_terminated(pipe_t *pipe_)`
- `int xjoin(const char *group_)`
- `int xleave(const char *group_)`
- `int connect_internal(const char *endpoint_uri_)`
- `private:
    
    void event(const endpoint_uri_pair_t &endpoint_uri_pair_,
                uint64_t values_[],
                uint64_t values_count_,
                uint64_t type_)`
- `void monitor_event(uint64_t event_,
                        const uint64_t values_[],
                        uint64_t values_count_,
                        const endpoint_uri_pair_t &endpoint_uri_pair_)`
- `void stop_monitor(bool send_monitor_stopped_event_ = true)`
- `void add_endpoint(const endpoint_uri_pair_t &endpoint_pair_,
                       own_t *endpoint_,
                       pipe_t *pipe_)`
- `public:
        void emplace(const char *endpoint_uri_, pipe_t *pipe_)`
- `int erase_pipes(const std::string &endpoint_uri_str_)`
- `void erase_pipe(const pipe_t *pipe_)`
- `void check_destroy()`
- `void extract_flags(const msg_t *msg_)`
- `int parse_uri(const char *uri_, std::string &protocol_, std::string &path_)`
- `int check_protocol(const std::string &protocol_)`
- `void attach_pipe(zmq::pipe_t *pipe_,
                      bool subscribe_to_all_ = false,
                      bool locally_initiated_ = false)`
- `int process_commands(int timeout_, bool throttle_)`
- `void update_pipe_options(int option_)`
- `std::string resolve_tcp_addr(std::string endpoint_uri_,
                                  const char *tcp_address_)`
- `std::string extract_connect_routing_id()`
- `bool connect_routing_id_is_set()`
- `void add_out_pipe(blob_t routing_id_, pipe_t *pipe_)`
- `bool has_out_pipe(const blob_t &routing_id_)`
- `out_pipe_t * lookup_out_pipe(const blob_t &routing_id_)`
- `void erase_out_pipe(const pipe_t *pipe_)`
- `out_pipe_t try_erase_out_pipe(const blob_t &routing_id_)`
- `bool any_of_out_pipes(Func func_)`

## 依赖

- `own.hpp`
- `array.hpp`
- `blob.hpp`
- `stdint.hpp`
- `poller.hpp`
- `i_poll_events.hpp`
- `i_mailbox.hpp`
- `clock.hpp`
- `pipe.hpp`
- `endpoint.hpp`
