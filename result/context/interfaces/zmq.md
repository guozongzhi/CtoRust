# zmq.cpp 接口摘要

## Struct

- `iovec`
- `zmq_poll_select_fds_t_`

## 自由函数

- `void zmq_version(int *major_, int *minor_, int *patch_)`
- `const char * zmq_strerror(int errnum_)`
- `int zmq_errno(void)`
- `void * zmq_ctx_new(void)`
- `int zmq_ctx_term(void *ctx_)`
- `int zmq_ctx_shutdown(void *ctx_)`
- `int zmq_ctx_set(void *ctx_, int option_, int optval_)`
- `int zmq_ctx_set_ext(void *ctx_,
                     int option_,
                     const void *optval_,
                     size_t optvallen_)`
- `int zmq_ctx_get(void *ctx_, int option_)`
- `int zmq_ctx_get_ext(void *ctx_, int option_, void *optval_, size_t *optvallen_)`
- `void * zmq_init(int io_threads_)`
- `int zmq_term(void *ctx_)`
- `int zmq_ctx_destroy(void *ctx_)`
- `zmq::socket_base_t * as_socket_base_t(void *s_)`
- `void * zmq_socket(void *ctx_, int type_)`
- `int zmq_close(void *s_)`
- `int zmq_setsockopt(void *s_,
                    int option_,
                    const void *optval_,
                    size_t optvallen_)`
- `int zmq_getsockopt(void *s_, int option_, void *optval_, size_t *optvallen_)`
- `int zmq_socket_monitor_versioned(void *s_, const char *addr_, uint64_t events_, int event_version_, int type_)`
- `int zmq_socket_monitor(void *s_, const char *addr_, int events_)`
- `int zmq_join(void *s_, const char *group_)`
- `int zmq_leave(void *s_, const char *group_)`
- `int zmq_bind(void *s_, const char *addr_)`
- `int zmq_connect(void *s_, const char *addr_)`
- `uint32_t zmq_connect_peer(void *s_, const char *addr_)`
- `int zmq_unbind(void *s_, const char *addr_)`
- `int zmq_disconnect(void *s_, const char *addr_)`
- `int s_sendmsg(zmq::socket_base_t *s_, zmq_msg_t *msg_, int flags_)`
- `int zmq_sendmsg(void *s_, zmq_msg_t *msg_, int flags_)`
- `int zmq_send(void *s_, const void *buf_, size_t len_, int flags_)`
- `int zmq_send_const(void *s_, const void *buf_, size_t len_, int flags_)`
- `int zmq_sendiov(void *s_, iovec *a_, size_t count_, int flags_)`
- `int s_recvmsg(zmq::socket_base_t *s_, zmq_msg_t *msg_, int flags_)`
- `int zmq_recvmsg(void *s_, zmq_msg_t *msg_, int flags_)`
- `int zmq_recv(void *s_, void *buf_, size_t len_, int flags_)`
- `int zmq_recviov(void *s_, iovec *a_, size_t *count_, int flags_)`
- `int zmq_msg_init(zmq_msg_t *msg_)`
- `int zmq_msg_init_size(zmq_msg_t *msg_, size_t size_)`
- `int zmq_msg_init_buffer(zmq_msg_t *msg_, const void *buf_, size_t size_)`
- `int zmq_msg_init_data(zmq_msg_t *msg_, void *data_, size_t size_, zmq_free_fn *ffn_, void *hint_)`
- `int zmq_msg_send(zmq_msg_t *msg_, void *s_, int flags_)`
- `int zmq_msg_recv(zmq_msg_t *msg_, void *s_, int flags_)`
- `int zmq_msg_close(zmq_msg_t *msg_)`
- `int zmq_msg_move(zmq_msg_t *dest_, zmq_msg_t *src_)`
- `int zmq_msg_copy(zmq_msg_t *dest_, zmq_msg_t *src_)`
- `void * zmq_msg_data(zmq_msg_t *msg_)`
- `size_t zmq_msg_size(const zmq_msg_t *msg_)`
- `int zmq_msg_more(const zmq_msg_t *msg_)`
- `int zmq_msg_get(const zmq_msg_t *msg_, int property_)`
- `int zmq_msg_set(zmq_msg_t *, int, int)`
- `int zmq_msg_set_routing_id(zmq_msg_t *msg_, uint32_t routing_id_)`
- `uint32_t zmq_msg_routing_id(zmq_msg_t *msg_)`
- `int zmq_msg_set_group(zmq_msg_t *msg_, const char *group_)`
- `const char * zmq_msg_group(zmq_msg_t *msg_)`
- `const char * zmq_msg_gets(const zmq_msg_t *msg_, const char *property_)`
- `int zmq_poller_poll(zmq_pollitem_t *items_, int nitems_, long timeout_)`
- `int zmq_poll(zmq_pollitem_t *items_, int nitems_, long timeout_)`
- `int zmq_poll_check_items_(zmq_pollitem_t *items_, int nitems_, long timeout_)`
- `m axfd(0)`
- `zmq_poll_select_fds_t_ zmq_poll_build_select_fds_(zmq_pollitem_t *items_, int nitems_, int &rc)`
- `timeval * zmq_poll_select_set_timeout_(long timeout_, bool first_pass, uint64_t now, uint64_t end, timeval &timeout)`
- `timespec * zmq_poll_select_set_timeout_(long timeout_, bool first_pass, uint64_t now, uint64_t end, timespec &timeout)`
- `int zmq_poll_select_check_events_(zmq_pollitem_t *items_,
                                   int nitems_,
                                   zmq_poll_select_fds_t_ &fds,
                                   int &nevents)`
- `bool zmq_poll_must_break_loop_(long timeout_,
                                int nevents,
                                bool &first_pass,
                                zmq::clock_t &clock,
                                uint64_t &now,
                                uint64_t &end)`
- `i f(rc <= 0)`
- `z mq_poll_build_select_fds_(items_, nitems_, rc)`
- `i f(rc == -1)`
- `w hile(true)`
- `void * zmq_poller_new(void)`
- `int zmq_poller_destroy(void **poller_p_)`
- `int check_poller(void *const poller_)`
- `int check_events(const short events_)`
- `int check_poller_registration_args(void *const poller_, void *const s_)`
- `int check_poller_fd_registration_args(void *const poller_,
                                              const zmq::fd_t fd_)`
- `int zmq_poller_size(void *poller_)`
- `int zmq_poller_add(void *poller_, void *s_, void *user_data_, short events_)`
- `int zmq_poller_add_fd(void *poller_,
                       zmq::fd_t fd_,
                       void *user_data_,
                       short events_)`
- `int zmq_poller_modify(void *poller_, void *s_, short events_)`
- `int zmq_poller_modify_fd(void *poller_, zmq::fd_t fd_, short events_)`
- `int zmq_poller_remove(void *poller_, void *s_)`
- `int zmq_poller_remove_fd(void *poller_, zmq::fd_t fd_)`
- `int zmq_poller_wait(void *poller_, zmq_poller_event_t *event_, long timeout_)`
- `int zmq_poller_wait_all(void *poller_,
                         zmq_poller_event_t *events_,
                         int n_events_,
                         long timeout_)`
- `int zmq_poller_fd(void *poller_, zmq_fd_t *fd_)`
- `int zmq_socket_get_peer_state(void *s_,
                               const void *routing_id_,
                               size_t routing_id_size_)`
- `void * zmq_timers_new(void)`
- `int zmq_timers_destroy(void **timers_p_)`
- `int zmq_timers_add(void *timers_,
                    size_t interval_,
                    zmq_timer_fn handler_,
                    void *arg_)`
- `int zmq_timers_cancel(void *timers_, int timer_id_)`
- `int zmq_timers_set_interval(void *timers_, int timer_id_, size_t interval_)`
- `int zmq_timers_reset(void *timers_, int timer_id_)`
- `long zmq_timers_timeout(void *timers_)`
- `int zmq_timers_execute(void *timers_)`
- `int zmq_proxy(void *frontend_, void *backend_, void *capture_)`
- `int zmq_proxy_steerable(void *frontend_,
                         void *backend_,
                         void *capture_,
                         void *control_)`
- `int zmq_device(int , void *frontend_, void *backend_)`
- `int zmq_has(const char *capability_)`
- `int zmq_socket_monitor_pipes_stats(void *s_)`

## 依赖

- `precompiled.hpp`
- `macros.hpp`
- `poller.hpp`
- `peer.hpp`
- `polling_util.hpp`
- `proxy.hpp`
- `socket_base.hpp`
- `stdint.hpp`
- `config.hpp`
- `likely.hpp`
- `clock.hpp`
- `ctx.hpp`
- `err.hpp`
- `msg.hpp`
- `fd.hpp`
- `metadata.hpp`
- `socket_poller.hpp`
- `timers.hpp`
- `ip.hpp`
- `address.hpp`
- `polling_util.hpp`
