# poller_base.hpp 接口摘要

## 类

### class poller_base_t

### class worker_poller_base_t : public poller_base_t

## Struct

- `i_poll_events`
- `timer_info_t`

## 自由函数

- `int get_load()`
- `void add_timer(int timeout_, zmq::i_poll_events *sink_, int id_)`
- `void cancel_timer(zmq::i_poll_events *sink_, int id_)`
- `protected:
    
    void adjust_load(int amount_)`
- `uint64_t execute_timers()`
- `void start(const char *name = NULL)`
- `protected:
    
    
    
    
    void check_thread()`
- `void stop_worker()`
- `private:
    
    static void worker_routine(void *arg_)`
- `void loop()`

## 依赖

- `clock.hpp`
- `atomic_counter.hpp`
- `ctx.hpp`
