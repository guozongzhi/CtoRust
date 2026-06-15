# 通用 C/C++ → Rust 翻译模式

适用于**任何** C/C++ 项目（非 libzmq 特定）。`libzmq` 示例见 `config.libzmq.yaml`。

## 类型映射

| C/C++ 类型 | Rust 类型 | 备注 |
|-----------|----------|------|
| `void` | `()` | |
| `bool` | `bool` | |
| `char` | `c_char` | |
| `int8_t` ... `int64_t` | `i8` ... `i64` | |
| `uint8_t` ... `uint64_t` | `u8` ... `u64` | |
| `size_t` | `usize` | |
| `int*`, `char*` | `*mut c_int`, `*mut c_char` | FFI |
| `T*` (拥有) | `Box<T>` | |
| `T*` (借用) | `&T` / `&mut T` | |
| `std::shared_ptr<T>` | `Arc<T>` | |
| `std::unique_ptr<T>` | `Box<T>` | |
| `std::vector<T>` | `Vec<T>` | |
| `std::map<K,V>` | `BTreeMap<K,V>` | |
| `std::unordered_map<K,V>` | `HashMap<K,V>` | |

## 所有权

| C++ | Rust |
|-----|------|
| 拷贝构造 | `#[derive(Clone)]` |
| 移动构造 | 字段 move |
| RAII | `Drop` trait |
| 虚析构 | `trait + Box<dyn Trait>` |
| `nullptr` 检查 | `Option<T>` |

## 错误处理

| C++ | Rust |
|-----|------|
| `int rc; if (rc != 0) return -1;` | `Result<T, E>` + `?` |
| `errno` | `std::io::Error` 或自定义 |
| `assert(x)` | `debug_assert!(x)` 或 `assert!()` |
| `abort()` | `std::process::abort()` 或 panic |

## 宏映射（libzmq 风格）

| 宏 | Rust |
|---|------|
| `ZMQ_FINAL` | 删除（Rust 类默认 final） |
| `ZMQ_NOEXCEPT` | 删除（Rust 默认 noexcept） |
| `ZMQ_NON_COPYABLE_NOR_MOVABLE(C)` | `PhantomData<*const ()>` |
| `ZMQ_ATOMIC_COUNTER_*` | `std::sync::atomic::AtomicU32` |
| `ZMQ_ATOMIC_PTR_*` | `std::sync::atomic::AtomicPtr<T>` |

非 libzmq 项目中如遇类似宏，按相同原则：跨平台抽象 → `cfg!()`，原子操作 → `Atomic*`，不可拷贝 → `PhantomData`。
