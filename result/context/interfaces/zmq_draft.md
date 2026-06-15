# zmq_draft.h 接口摘要

## 自由函数

- `int zmq_ctx_set_ext(void *context_,
                     int option_,
                     const void *optval_,
                     size_t optvallen_)`
- `int zmq_ctx_get_ext(void *context_,
                     int option_,
                     void *optval_,
                     size_t *optvallen_)`
- `int zmq_join(void *s_, const char *group_)`
- `int zmq_leave(void *s_, const char *group_)`
- `int zmq_msg_set_routing_id(zmq_msg_t *msg_, uint32_t routing_id_)`
- `uint32_t zmq_msg_routing_id(zmq_msg_t *msg_)`
- `int zmq_msg_set_group(zmq_msg_t *msg_, const char *group_)`
- `const char * zmq_msg_group(zmq_msg_t *msg_)`
- `int zmq_msg_init_buffer(zmq_msg_t *msg_, const void *buf_, size_t size_)`
- `void * zmq_poller_new(void)`
- `int zmq_poller_destroy(void **poller_p_)`
- `int zmq_poller_size(void *poller_)`
- `int zmq_poller_add(void *poller_,
                    void *socket_,
                    void *user_data_,
                    short events_)`
- `int zmq_poller_modify(void *poller_, void *socket_, short events_)`
- `int zmq_poller_remove(void *poller_, void *socket_)`
- `int zmq_poller_wait(void *poller_, zmq_poller_event_t *event_, long timeout_)`
- `int zmq_poller_wait_all(void *poller_,
                         zmq_poller_event_t *events_,
                         int n_events_,
                         long timeout_)`
- `zmq_fd_t zmq_poller_fd(void *poller_)`
- `int zmq_poller_add_fd(void *poller_,
                       zmq_fd_t fd_,
                       void *user_data_,
                       short events_)`
- `int zmq_poller_modify_fd(void *poller_, zmq_fd_t fd_, short events_)`
- `int zmq_poller_remove_fd(void *poller_, zmq_fd_t fd_)`
- `int zmq_socket_get_peer_state(void *socket_,
                               const void *routing_id_,
                               size_t routing_id_size_)`
- `int zmq_socket_monitor_versioned(void *s_, const char *addr_, uint64_t events_, int event_version_, int type_)`
- `int zmq_socket_monitor_pipes_stats(void *s_)`
- `int zmq_ppoll(zmq_pollitem_t *items_,
               int nitems_,
               long timeout_,
               const sigset_t *sigmask_)`
- `int zmq_ppoll(zmq_pollitem_t *items_,
               int nitems_,
               long timeout_,
               const void *sigmask_)`
