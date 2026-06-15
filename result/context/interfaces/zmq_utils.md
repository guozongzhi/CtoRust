# zmq_utils.cpp 接口摘要

## 自由函数

- `void zmq_sleep(int seconds_)`
- `void * zmq_stopwatch_start()`
- `unsigned long zmq_stopwatch_intermediate(void *watch_)`
- `unsigned long zmq_stopwatch_stop(void *watch_)`
- `void * zmq_threadstart(zmq_thread_fn *func_, void *arg_)`
- `void zmq_threadclose(void *thread_)`
- `char * zmq_z85_encode(char *dest_, const uint8_t *data_, size_t size_)`
- `uint8_t * zmq_z85_decode(uint8_t *dest_, const char *string_)`
- `int zmq_curve_keypair(char *z85_public_key_, char *z85_secret_key_)`
- `int zmq_curve_public(char *z85_public_key_, const char *z85_secret_key_)`
- `void * zmq_atomic_counter_new(void)`
- `void zmq_atomic_counter_set(void *counter_, int value_)`
- `int zmq_atomic_counter_inc(void *counter_)`
- `int zmq_atomic_counter_dec(void *counter_)`
- `int zmq_atomic_counter_value(void *counter_)`
- `void zmq_atomic_counter_destroy(void **counter_p_)`

## 依赖

- `precompiled.hpp`
- `macros.hpp`
- `clock.hpp`
- `err.hpp`
- `thread.hpp`
- `atomic_counter.hpp`
- `atomic_ptr.hpp`
- `random.hpp`
