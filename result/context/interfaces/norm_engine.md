# norm_engine.hpp 接口摘要

## 类

### class io_thread_t

### class msg_t

### class session_base_t

### class norm_engine_t

### class session_base_t

### class NormRxStreamState

### class List

### class Iterator

## 自由函数

- `int init(const char *network_, bool send, bool recv)`
- `void shutdown()`
- `void in_event()`
- `private:
    void unplug()`
- `void send_data()`
- `void recv_data(NormObjectHandle stream)`
- `NormObjectHandle GetStreamHandle()`
- `bool Init()`
- `void SetRxReady(bool state)`
- `bool IsRxReady()`
- `void SetSync(bool state)`
- `bool InSync()`
- `char * AccessBuffer()`
- `size_t GetBytesNeeded()`
- `void IncrementBufferCount(size_t count)`
- `msg_t * AccessMsg()`
- `int Decode()`
- `void Append(NormRxStreamState &item)`
- `void Remove(NormRxStreamState &item)`
- `bool IsEmpty()`
- `void Destroy()`
- `NormRxStreamState * GetNextItem()`
- `List * AccessList()`

## 依赖

- `io_object.hpp`
- `i_engine.hpp`
- `options.hpp`
- `v2_decoder.hpp`
- `v2_encoder.hpp`
