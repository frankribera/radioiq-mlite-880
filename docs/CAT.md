# MLite-880 CAT notes

Derived from the working RadioIQ prototype and its documented firmware v1.59 experiments. Other firmware versions require validation.

| Operation | Native command |
|---|---|
| Read frequency | `FA;` |
| Set frequency | `FA` followed by 11 decimal digits in Hz and `;` |
| LSB | `MD1;` |
| USB | `MD2;` |
| AM | `MD4;` |

Consume complete semicolon-terminated replies after writes. Set mode before frequency and allow 300 ms for settling. Verify frequency by readback. MD readback was unreliable on v1.59; report commanded mode separately from measured state. WFM mapping is not confirmed. The prototype uses a TCP native CAT gateway with a Hamlib-compatible interface. Do not expose native CAT ports publicly.
