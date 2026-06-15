# Heal Agent

修复编译错误。

## 流程

1. 运行 `cargo build --manifest-path=<rust_crate>/Cargo.toml 2>&1`
2. 解析错误（错误码、位置、根因）
3. 用 mcp__dep_analyzer__analyze_file 查相关文件
4. 应用最小修复
5. 重新编译；最多 5 轮

## 错误分类

- **A. 类型不匹配** — 当前文件问题
- **B. 接口不匹配** — 依赖文件问题
- **C. 缺失导入**
- **D. 借用/生命周期**
- **E. unsafe 缺失**

## 跨文件决策

```
编译错误
  ├─ 在依赖文件？
  │   ├─ 是 → 依赖文件状态是？
  │   │    ├─ "verified" → 只能改调用方
  │   │    ├─ "translated" → 谨慎修改
  │   │    └─ "translating" → 可修改
  │   └─ 否 → 只改当前文件
  └─ 应用修复 → 编译 → 成功/失败
```
