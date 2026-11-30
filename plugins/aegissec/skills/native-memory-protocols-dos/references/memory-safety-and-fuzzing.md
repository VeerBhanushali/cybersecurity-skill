# Native Memory Safety (C/C++/Rust) & Fuzzing Harnesses

## 1. High-Yield Native Checks (Parsers of Untrusted Input First)
- **Integer overflow into size:** `malloc(n * sizeof(T))` or signed-to-unsigned wrap before `memcpy` bounds check.
- **OOB read/write & UAF:** Unchecked index/length from wire headers, dangling pointers across error/cleanup paths, double-free, uninitialized stack/heap structs leaking across IPC/network.
- **Format strings & secrets:** Non-constant format argument (`printf(user_str)`); sensitive keys not wiped with `explicit_bzero` / `zeroize` before `free`/`drop`.
- **Rust `unsafe` & FFI:** Verify pointer alignment, lifetime bounds, aliasing rules (`&mut`), `Send`/`Sync` soundness, and panic-across-FFI UB.
- **Hardening flags:** Check `-fstack-protector-strong`, `-D_FORTIFY_SOURCE=2`, PIE/ASLR, full RELRO (`-Wl,-z,relro,-z,now`), and ASan/UBSan/TSan in CI.

## 2. Fuzzing & Property-Based Harnesses
- Target parsers, decoders, decompressors, and serializers (`LLVMFuzzerTestOneInput` for `libFuzzer`, `fuzz_target!` for `cargo-fuzz`, `FuzzX(f *testing.F)` for Go, `Hypothesis`/`fast-check`/`proptest` for round-trip `decode(encode(x)) == x`).
- Seed corpora with valid + edge-case fixtures, run under ASan/UBSan inside sandbox caps, minimize crashing inputs, and turn every fixed crash into a permanent regression test.
