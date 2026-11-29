---
name: graalvm-native
description: Keeping Java code compatible with GraalVM native images and testing the binary. Use when adding libraries, reflection, resources or build settings to Java code.
---

# graalvm-native

Builds on: java25

- Avoid reflection, runtime classpath scanning and dynamic `Class.forName`; prefer compile-time generation.
- Check a new library for reachability metadata before adopting it; commit any generated metadata under `META-INF/native-image/`.
- Build with `-march=compatibility`; images are built per architecture, never cross-compiled.
- The JVM is the inner loop; CI builds the native image and tests the binary itself.
- Set the heap explicitly and measure before claiming a startup or memory gain.
