# endpoint.hpp 接口摘要

## Struct

- `endpoint_uri_pair_t`

## Enum

- `endpoint_type_t`

## 自由函数

- `const std::string & identifier()`
- `endpoint_uri_pair_t make_unconnected_connect_endpoint_pair(const std::string &endpoint_)`
- `endpoint_uri_pair_t make_unconnected_bind_endpoint_pair(const std::string &endpoint_)`
