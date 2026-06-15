# decoder_allocators.hpp 接口摘要

## 类

### class c_single_allocator

### class shared_message_memory_allocator

## 自由函数

- `unsigned char * allocate()`
- `void deallocate()`
- `std::size_t size()`
- `void resize(std::size_t new_size_)`
- `s hared_message_memory_allocator(std::size_t bufsize_,
                                     std::size_t max_messages_)`
- `unsigned char * release()`
- `void inc_ref()`
- `void call_dec_ref(void *, void *hint_)`
- `unsigned char * data()`
- `unsigned char * buffer()`
- `zmq::msg_t::content_t * provide_content()`
- `void advance_content()`
- `private:
    void clear()`

## 依赖

- `atomic_counter.hpp`
- `msg.hpp`
- `err.hpp`
