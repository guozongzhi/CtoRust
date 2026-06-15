# own.hpp 接口摘要

## 类

### class ctx_t

### class io_thread_t

### class own_t : public object_t

## 自由函数

- `o wn_t(zmq::io_thread_t *io_thread_, const options_t &options_)`
- `void inc_seqnum()`
- `void register_term_acks(int count_)`
- `void unregister_term_ack()`
- `protected:
    
    void launch_child(own_t *object_)`
- `void term_child(own_t *object_)`
- `void terminate()`
- `bool is_terminating()`
- `void process_destroy()`
- `private:
    
    void set_owner(own_t *owner_)`
- `void check_term_acks()`

## 依赖

- `object.hpp`
- `options.hpp`
- `atomic_counter.hpp`
- `stdint.hpp`
