# Safe Rust API 设计指南

为 C/C++ 库写 Rust 包装层时遵循的原则。

## 资源管理

- 用 `Drop` 而非手动 `close()` / `destroy()`
- `Context` / `Socket` / `Message` 都 RAII
- 错误时 `?` 传播，不要 panic

## 类型安全

- 用 enum 替代 `c_int` 常量（`SocketType::Pair` vs `0`）
- 句柄用 `NonNull<T>` 包装，构造时 null 检查
- 字符串用 `&str` / `CString`，不用 `*const c_char`

## 错误处理

- 公共 API 返回 `Result<T, ZmqError>`（或项目特定错误）
- `ZmqError` 实现 `std::error::Error + Display`
- 不暴露 errno 数值

## 线程安全

- 明确标记 `Send` / `Sync`（与 libzmq 文档一致）
- 不可跨线程共享的 socket 不实现 `Send`
- 共享状态用 `Arc<Mutex<T>>` 或 `Arc<RwLock<T>>`

## FFI 边界

- FFI 函数集中在 `ffi.rs`，整个文件 `unsafe`
- `safe_api.rs` 提供 Rust 习惯用法
- 每个 `unsafe` 块加 `// SAFETY: ...` 注释
- 目标 `unsafe` 比例 < 10%

## 性能

- 用 `#[inline]` 标注热路径
- FFI 调用可考虑 `Arc<ZeroCopySlice>` 避免 memcpy
- 避免不必要的 `clone()`

## 命名

- C 函数名 `zmq_xxx` → Rust 方法名（去前缀）`Context::socket` 而非 `zmq_socket`
- 类名保持 PascalCase
- 常量改 SCREAMING_SNAKE
