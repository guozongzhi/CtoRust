# thread.hpp 接口摘要

## 类

### class thread_t

## 自由函数

- `_ thread_sched_policy(ZMQ_THREAD_SCHED_POLICY_DFLT)`
- `void start(thread_fn *tfn_, void *arg_, const char *name_)`
- `bool get_started()`
- `bool is_current_thread()`
- `void stop()`
- `void setSchedulingParameters(int priority_,
                                  int scheduling_policy_,
                                  const std::set<int> &affinity_cpus_)`
- `void applySchedulingParameters()`
- `void applyThreadName()`
