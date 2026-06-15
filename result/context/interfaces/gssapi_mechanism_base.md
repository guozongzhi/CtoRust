# gssapi_mechanism_base.hpp 接口摘要

## 类

### class msg_t

### class gssapi_mechanism_base_t : public virtual

## 自由函数

- `protected:
    
    
    int produce_initiate(msg_t *msg_, void *data_, size_t data_len_)`
- `int process_initiate(msg_t *msg_, void **data_, size_t &data_len_)`
- `int produce_ready(msg_t *msg_)`
- `int process_ready(msg_t *msg_)`
- `int encode_message(msg_t *msg_)`
- `int decode_message(msg_t *msg_)`
- `const gss_OID convert_nametype(int zmq_name_type_)`
- `int acquire_credentials(char *principal_name_,
                                    gss_cred_id_t *cred_,
                                    gss_OID name_type_)`

## 依赖

- `mechanism_base.hpp`
- `options.hpp`
